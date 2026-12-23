"""C++ 编译、代码规范检查、运行与输出比对（本地判题内核）。

设计取舍：
    * 用 g++ 编译，``-std=c++17 -O2 -pipe -Wall -Wextra -static``，警告不视为错误；
    * 支持完整程序（full）与函数题（function：用户代码写入 user.hpp，由 harness.cpp 包含）；
    * 判题前执行代码规范检查（去注释与字面量后做 forbid/require 匹配），不通过判 RULE；
    * 每个测试点单独进程，stdin/stdout 重定向到文件，避免管道死锁；
    * CPU 时间超时 + 墙钟兜底 + 输出大小上限 + Windows Job Object 内存上限；
    * 退出码 3 视为内存检查失败（memcheck.hpp）。
"""

from __future__ import annotations

import os
import re
import shutil
import subprocess
import time
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HARNESS_COMMON = ROOT / "harness_common"

GXX = os.environ.get("CPP_OJ_GXX") or shutil.which("g++") or "g++"

COMPILE_FLAGS = ["-std=c++17", "-O2", "-pipe", "-Wall", "-Wextra"]
OUTPUT_CAP = 1 << 20  # 1 MiB
SOURCE_CAP = 256 * 1024
CREATE_NO_WINDOW = 0x08000000


class JudgeError(Exception):
    """判题环境错误。"""


def make_workdir(base: Path, prefix: str) -> Path:
    """在 base 下创建一个可写的临时目录。"""
    base.mkdir(parents=True, exist_ok=True)
    for _ in range(64):
        candidate = base / f"{prefix}{uuid.uuid4().hex[:12]}"
        try:
            candidate.mkdir()
            return candidate
        except FileExistsError:
            continue
    raise JudgeError(f"无法在 {base} 下创建临时目录")


# --------------------------------------------------------------------------
# Windows 资源限制
# --------------------------------------------------------------------------

_job_api = None


def _job_limits_available() -> bool:
    global _job_api
    if os.name != "nt":
        return False
    if _job_api is not None:
        return bool(_job_api)
    try:
        import ctypes
        from ctypes import wintypes

        class IO_COUNTERS(ctypes.Structure):
            _fields_ = [
                ("ReadOperationCount", ctypes.c_ulonglong),
                ("WriteOperationCount", ctypes.c_ulonglong),
                ("OtherOperationCount", ctypes.c_ulonglong),
                ("ReadTransferCount", ctypes.c_ulonglong),
                ("WriteTransferCount", ctypes.c_ulonglong),
                ("OtherTransferCount", ctypes.c_ulonglong),
            ]

        class BASIC_LIMIT(ctypes.Structure):
            _fields_ = [
                ("PerProcessUserTimeLimit", wintypes.LARGE_INTEGER),
                ("PerJobUserTimeLimit", wintypes.LARGE_INTEGER),
                ("LimitFlags", wintypes.DWORD),
                ("MinimumWorkingSetSize", ctypes.c_size_t),
                ("MaximumWorkingSetSize", ctypes.c_size_t),
                ("ActiveProcessLimit", wintypes.DWORD),
                ("Affinity", ctypes.c_size_t),
                ("PriorityClass", wintypes.DWORD),
                ("SchedulingClass", wintypes.DWORD),
            ]

        class EXTENDED_LIMIT(ctypes.Structure):
            _fields_ = [
                ("BasicLimitInformation", BASIC_LIMIT),
                ("IoInfo", IO_COUNTERS),
                ("ProcessMemoryLimit", ctypes.c_size_t),
                ("JobMemoryLimit", ctypes.c_size_t),
                ("PeakProcessMemoryUsed", ctypes.c_size_t),
                ("PeakJobMemoryUsed", ctypes.c_size_t),
            ]

        kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
        kernel32.CreateJobObjectW.restype = wintypes.HANDLE
        kernel32.CreateJobObjectW.argtypes = [wintypes.LPVOID, wintypes.LPCWSTR]
        kernel32.SetInformationJobObject.argtypes = [
            wintypes.HANDLE, ctypes.c_int, wintypes.LPVOID, wintypes.DWORD
        ]
        kernel32.AssignProcessToJobObject.argtypes = [wintypes.HANDLE, wintypes.HANDLE]
        kernel32.CloseHandle.argtypes = [wintypes.HANDLE]
        _job_api = (ctypes, wintypes, kernel32, EXTENDED_LIMIT)
        return True
    except Exception:  # pragma: no cover
        _job_api = False
        return False


def _make_job(memory_mb: int):
    if not _job_limits_available():
        return None
    ctypes, _, kernel32, EXTENDED_LIMIT = _job_api
    try:
        handle = kernel32.CreateJobObjectW(None, None)
        if not handle:
            return None
        info = EXTENDED_LIMIT()
        limit_process_memory = 0x00000100
        limit_kill_on_close = 0x00002000
        info.BasicLimitInformation.LimitFlags = limit_process_memory | limit_kill_on_close
        info.ProcessMemoryLimit = int(memory_mb) * 1024 * 1024
        ok = kernel32.SetInformationJobObject(handle, 9, ctypes.byref(info), ctypes.sizeof(info))
        if not ok:
            kernel32.CloseHandle(handle)
            return None
        return handle
    except Exception:  # pragma: no cover
        return None


def _assign_job(job, proc) -> bool:
    if not job:
        return False
    try:
        _, _, kernel32, _ = _job_api
        return bool(kernel32.AssignProcessToJobObject(job, int(proc._handle)))
    except Exception:  # pragma: no cover
        return False


def _close_job(job) -> None:
    if not job:
        return
    try:
        _, _, kernel32, _ = _job_api
        kernel32.CloseHandle(job)
    except Exception:  # pragma: no cover
        pass


# --------------------------------------------------------------------------
# 代码规范检查
# --------------------------------------------------------------------------

def strip_cpp_comments_and_literals(source: str) -> str:
    """移除 C++ 注释与字符串/字符字面量（保留换行），避免正则误伤。"""
    out: list[str] = []
    n = len(source)
    i = 0
    while i < n:
        ch = source[i]
        # 单行注释
        if ch == "/" and i + 1 < n and source[i + 1] == "/":
            i += 2
            while i < n and source[i] != "\n":
                i += 1
            out.append(" ")
            continue
        # 块注释
        if ch == "/" and i + 1 < n and source[i + 1] == "*":
            i += 2
            while i + 1 < n and not (source[i] == "*" and source[i + 1] == "/"):
                if source[i] == "\n":
                    out.append("\n")
                i += 1
            i = min(n, i + 2)
            out.append(" ")
            continue
        # 原始字符串字面量 R"delim(...)delim"
        if ch == "R" and i + 1 < n and source[i + 1] == '"':
            j = i + 2
            while j < n and source[j] != "(" and source[j] not in " \t\r\n()\\":
                j += 1
            if j < n and source[j] == "(":
                delim = source[i + 2:j]
                end_seq = ")" + delim + '"'
                k = source.find(end_seq, j + 1)
                if k != -1:
                    for c in source[i:k + len(end_seq)]:
                        if c == "\n":
                            out.append("\n")
                    out.append(" ")
                    i = k + len(end_seq)
                    continue
        # 字符串或字符字面量
        if ch in ('"', "'"):
            quote = ch
            out.append(" ")
            i += 1
            while i < n:
                if source[i] == "\\" and i + 1 < n:
                    if source[i + 1] == "\n":
                        out.append("\n")
                    i += 2
                    continue
                if source[i] == quote:
                    i += 1
                    break
                if source[i] == "\n":
                    out.append("\n")
                i += 1
            continue
        out.append(ch)
        i += 1
    return "".join(out)


_BEGIN_RE = re.compile(r"(?m)^[ \t]*//[ \t]*>>>[ \t]*BEGIN USER CODE[ \t]*\r?$")
_END_RE = re.compile(r"(?m)^[ \t]*//[ \t]*<<<[ \t]*END USER CODE[ \t]*\r?$")


def extract_user_code(problem, source: str) -> tuple[bool, str]:
    """函数题提取 BEGIN/END 之间的用户代码；兼容只提交纯函数代码的情况。"""
    if problem.mode != "function":
        return True, source
    m_begin = _BEGIN_RE.search(source)
    m_end = _END_RE.search(source)
    if m_begin and m_end:
        if m_begin.end() > m_end.start():
            return False, "代码规范不符：// >>> BEGIN USER CODE 必须在 // <<< END USER CODE 之前"
        snippet = source[m_begin.end():m_end.start()].strip("\r\n")
        if not snippet.strip():
            return False, "代码规范不符：BEGIN 与 END 之间没有检测到任何代码"
        return True, snippet + "\n"
    if m_begin or m_end:
        return False, "代码规范不符：未找到成对的 // >>> BEGIN USER CODE 与 // <<< END USER CODE 标记，请保留模板标记后重试"
    clean = strip_cpp_comments_and_literals(source)
    if re.search(r"\bmain\s*\(", clean):
        return False, "代码规范不符：提交包含 main 的完整代码时，请保留模板中的 // >>> BEGIN USER CODE 与 // <<< END USER CODE 标记"
    return True, source


def check_rules(problem, source: str) -> tuple[bool, str]:
    """检查用户代码是否符合题目 forbid / require 规范。"""
    ok, extracted = extract_user_code(problem, source)
    if not ok:
        return False, extracted
    clean = strip_cpp_comments_and_literals(extracted)
    forbid_rules = list(problem.forbid)
    if problem.mode == "function":
        forbid_rules.append({
            "pattern": r"\bmain\s*\(",
            "message": "函数补全区内不需要写 main，请只在 BEGIN 与 END 之间实现要求的函数或类",
        })
    for rule in forbid_rules:
        pattern = rule.get("pattern", "")
        if pattern and re.search(pattern, clean):
            msg = rule.get("message") or f"代码中包含禁止使用的写法（{pattern}）"
            return False, f"代码规范不符：{msg}"
    for rule in problem.require:
        pattern = rule.get("pattern", "")
        if pattern and not re.search(pattern, clean):
            msg = rule.get("message") or f"代码中缺少要求使用的写法（{pattern}）"
            return False, f"代码规范不符：{msg}"
    return True, ""


# --------------------------------------------------------------------------
# 编译
# --------------------------------------------------------------------------

def compiler_version() -> str:
    try:
        out = subprocess.run([GXX, "--version"], capture_output=True, text=True, timeout=10)
        return (out.stdout or out.stderr).splitlines()[0].strip()
    except Exception:
        return ""


def compile_program(
    problem,
    source: str,
    workdir: Path,
    exe_name: str = "main.exe",
    timeout: float = 30.0,
) -> tuple[bool, str]:
    """编译 C++ 源码（支持 full / function 两种题型），返回 (是否成功, 编译器输出)。"""
    if len(source.encode("utf-8")) > SOURCE_CAP:
        return False, "源代码过大（上限 256 KiB）。"
    workdir.mkdir(parents=True, exist_ok=True)
    main_path = workdir / "main.cpp"
    if problem.mode == "function":
        if not problem.harness_path.exists():
            return False, f"题库配置错误：函数题缺少 {problem.harness_path.name}"
        ok_ext, user_code = extract_user_code(problem, source)
        if not ok_ext:
            return False, user_code
        user_path = workdir / "user.hpp"
        user_path.write_text(user_code, encoding="utf-8", newline="\n")
        harness_src = problem.harness_path.read_text(encoding="utf-8")
        main_path.write_text(harness_src, encoding="utf-8", newline="\n")
    else:
        main_path.write_text(source, encoding="utf-8", newline="\n")

    exe_path = workdir / exe_name
    extra_flags = ["-static"] if os.name == "nt" else []
    cmd = [
        GXX,
        *COMPILE_FLAGS,
        *extra_flags,
        f"-I{HARNESS_COMMON}",
        "-o",
        str(exe_path),
        str(main_path),
    ]
    try:
        proc = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=timeout,
            encoding="utf-8",
            errors="replace",
            cwd=str(workdir),
        )
    except FileNotFoundError:
        return False, f"找不到编译器 {GXX!r}，请安装 MinGW-w64 并把 g++ 加入 PATH（或设置环境变量 CPP_OJ_GXX）。"
    except subprocess.TimeoutExpired:
        return False, "编译超时（30 秒），请检查代码是否过于庞大或模板递归过深。"
    log = (proc.stdout or "") + (proc.stderr or "")
    log = _clean_log(log, workdir)
    if proc.returncode != 0 or not exe_path.exists():
        return False, log.strip() or "编译失败（编译器没有输出）。"
    return True, log.strip()


def _clean_log(log: str, workdir: Path) -> str:
    for base in (workdir, HARNESS_COMMON):
        s = str(base)
        s_slash = s.replace("\\", "/")
        for prefix in (s + os.sep, s_slash + "/", s, s_slash):
            log = log.replace(prefix, "")
    return log.replace("\r\n", "\n")


# --------------------------------------------------------------------------
# 运行
# --------------------------------------------------------------------------

def _read_text(path: Path, cap: int = OUTPUT_CAP) -> str:
    try:
        data = path.read_bytes()[:cap]
    except FileNotFoundError:
        return ""
    return data.decode("utf-8", errors="replace")


# --------------------------------------------------------------------------
# CPU 时间（Windows）
# --------------------------------------------------------------------------

_cpu_api = None


def _cpu_api_ready() -> bool:
    global _cpu_api
    if os.name != "nt":
        return False
    if _cpu_api is not None:
        return bool(_cpu_api)
    try:
        import ctypes
        from ctypes import wintypes

        class FILETIME(ctypes.Structure):
            _fields_ = [
                ("dwLowDateTime", wintypes.DWORD),
                ("dwHighDateTime", wintypes.DWORD),
            ]

        k32 = ctypes.WinDLL("kernel32", use_last_error=True)
        k32.OpenProcess.argtypes = [wintypes.DWORD, wintypes.BOOL, wintypes.DWORD]
        k32.OpenProcess.restype = wintypes.HANDLE
        k32.GetProcessTimes.argtypes = [
            wintypes.HANDLE,
            ctypes.POINTER(FILETIME), ctypes.POINTER(FILETIME),
            ctypes.POINTER(FILETIME), ctypes.POINTER(FILETIME),
        ]
        k32.GetProcessTimes.restype = wintypes.BOOL
        k32.CloseHandle.argtypes = [wintypes.HANDLE]
        _cpu_api = (ctypes, wintypes, k32, FILETIME)
        return True
    except Exception:  # pragma: no cover
        _cpu_api = False
        return False


def _open_timing_handle(pid: int):
    if not _cpu_api_ready():
        return None
    try:
        _, _, k32, _ = _cpu_api
        handle = k32.OpenProcess(0x1000, False, pid)
        return handle or None
    except Exception:  # pragma: no cover
        return None


def _read_cpu_ms(handle) -> int | None:
    if not handle or not _cpu_api:
        return None
    try:
        ctypes, _, k32, FILETIME = _cpu_api
        creation = FILETIME()
        exit_time = FILETIME()
        kernel = FILETIME()
        user = FILETIME()
        ok = k32.GetProcessTimes(
            handle,
            ctypes.byref(creation), ctypes.byref(exit_time),
            ctypes.byref(kernel), ctypes.byref(user),
        )
        if not ok:
            return None

        def to_int(ft) -> int:
            return (int(ft.dwHighDateTime) << 32) | int(ft.dwLowDateTime)

        total_100ns = to_int(kernel) + to_int(user)
        return int(total_100ns // 10000)
    except Exception:  # pragma: no cover
        return None


def _close_handle(handle) -> None:
    if not handle or not _cpu_api:
        return
    try:
        _, _, k32, _ = _cpu_api
        k32.CloseHandle(handle)
    except Exception:  # pragma: no cover
        pass


def run_process(
    exe_path: Path,
    input_path: Path | None,
    workdir: Path,
    time_limit_ms: int,
    memory_limit_mb: int = 256,
    tag: str = "run",
) -> dict:
    """运行一个可执行文件，返回 verdict / stdout / stderr / time_ms / message。"""
    out_path = workdir / f"{tag}.out"
    err_path = workdir / f"{tag}.err"
    stdout_f = open(out_path, "wb")
    stderr_f = open(err_path, "wb")
    stdin_f = open(input_path, "rb") if input_path is not None else None
    job = _make_job(memory_limit_mb)
    started = time.perf_counter()
    cpu_handle = None
    wall_ms = 0
    cpu_ms: int | None = None
    killed_for: str | None = None
    try:
        try:
            proc = subprocess.Popen(
                [str(exe_path)],
                stdin=stdin_f,
                stdout=stdout_f,
                stderr=stderr_f,
                cwd=str(workdir),
                creationflags=CREATE_NO_WINDOW if os.name == "nt" else 0,
            )
        except OSError as exc:
            return {"verdict": "RE", "stdout": "", "stderr": f"无法启动程序: {exc}",
                    "time_ms": 0, "message": "启动失败"}
        _assign_job(job, proc)
        cpu_handle = _open_timing_handle(proc.pid)
        limit = max(0.05, time_limit_ms / 1000.0)
        wall_limit = limit + 15.0
        while True:
            rc = proc.poll()
            if rc is not None:
                break
            elapsed = time.perf_counter() - started
            cpu_ms = _read_cpu_ms(cpu_handle)
            if cpu_ms is not None:
                if cpu_ms > time_limit_ms:
                    killed_for = "TLE"
                    _kill(proc)
                    break
            elif elapsed > limit:
                killed_for = "TLE"
                _kill(proc)
                break
            if elapsed > wall_limit:
                killed_for = "TLE"
                _kill(proc)
                break
            try:
                if out_path.stat().st_size > OUTPUT_CAP or err_path.stat().st_size > OUTPUT_CAP:
                    killed_for = "OLE"
                    _kill(proc)
                    break
            except OSError:
                pass
            time.sleep(0.004)
        wall_ms = int((time.perf_counter() - started) * 1000)
        try:
            proc.wait(timeout=2)
        except subprocess.TimeoutExpired:  # pragma: no cover
            _kill(proc)
        if cpu_ms is None:
            cpu_ms = _read_cpu_ms(cpu_handle)
    finally:
        stdout_f.close()
        stderr_f.close()
        if stdin_f is not None:
            stdin_f.close()
        _close_handle(cpu_handle)
        _close_job(job)

    stdout = _read_text(out_path)
    stderr = _read_text(err_path, 8192)
    stderr = _clean_log(stderr, workdir)
    time_ms = cpu_ms if cpu_ms is not None else wall_ms
    time_ms = max(1, int(time_ms))
    if killed_for == "TLE" or (cpu_ms is not None and cpu_ms > time_limit_ms):
        return {"verdict": "TLE", "stdout": stdout[:4096], "stderr": stderr,
                "time_ms": time_limit_ms,
                "message": f"超过时间限制 {time_limit_ms} ms（按 CPU 时间计算）"}
    if killed_for == "OLE":
        return {"verdict": "OLE", "stdout": stdout[:4096], "stderr": stderr,
                "time_ms": time_ms, "message": "输出超过 1 MiB 上限"}
    if proc.returncode != 0:
        code = proc.returncode
        msg = f"运行时错误（退出码 {code}）"
        if code == 3:
            msg = "内存检查失败（见 stderr）"
        elif code in (0xC0000005 - (1 << 32), -1073741819, 0xC0000005, -11):
            msg = "运行时错误：段错误（非法内存访问）"
        elif code in (0xC00000FD - (1 << 32), -1073741571, 0xC00000FD):
            msg = "运行时错误：栈溢出（递归太深或局部数组太大）"
        elif code in (0xC0000409 - (1 << 32), -1073740791, 0xC0000409, -6):
            msg = "程序异常终止（未捕获的异常或 abort）"
        return {"verdict": "RE", "stdout": stdout[:4096], "stderr": stderr,
                "time_ms": time_ms, "message": msg}
    return {"verdict": "OK", "stdout": stdout, "stderr": stderr, "time_ms": time_ms, "message": ""}


def _kill(proc) -> None:
    try:
        proc.kill()
    except Exception:  # pragma: no cover
        pass


# --------------------------------------------------------------------------
# 输出比对
# --------------------------------------------------------------------------

def _as_float(token: str) -> float | None:
    try:
        return float(token)
    except ValueError:
        return None


def compare(expected: str, actual: str, checker: str = "tokens") -> tuple[bool, str]:
    """返回 (是否通过, 说明)。"""
    if checker == "exact":
        exp = expected.replace("\r\n", "\n")
        act = actual.replace("\r\n", "\n")
        if exp == act or exp.rstrip("\n") == act.rstrip("\n"):
            return True, ""
        return False, "输出与答案不完全一致（本题严格比对空格与换行）"
    if checker.startswith("float"):
        eps = 1e-6
        if ":" in checker:
            try:
                eps = float(checker.split(":", 1)[1])
            except ValueError:
                pass
        exp_tokens = expected.split()
        act_tokens = actual.split()
        if len(exp_tokens) != len(act_tokens):
            return False, f"输出项数不同：期望 {len(exp_tokens)} 项，实际 {len(act_tokens)} 项"
        for i, (e, a) in enumerate(zip(exp_tokens, act_tokens), 1):
            ev, av = _as_float(e), _as_float(a)
            if ev is None or av is None:
                if e != a:
                    return False, f"第 {i} 个输出项不一致：期望 {e!r}，实际 {a!r}"
                continue
            if abs(ev - av) > eps * max(1.0, abs(ev)):
                return False, f"第 {i} 个输出项误差过大：期望 {e}，实际 {a}"
        return True, ""
    exp_tokens = expected.split()
    act_tokens = actual.split()
    if exp_tokens == act_tokens:
        return True, ""
    if len(exp_tokens) != len(act_tokens):
        return False, f"输出项数不同：期望 {len(exp_tokens)} 项，实际 {len(act_tokens)} 项"
    for i, (e, a) in enumerate(zip(exp_tokens, act_tokens), 1):
        if e != a:
            return False, f"第 {i} 个输出项不一致：期望 {e!r}，实际 {a!r}"
    return False, "输出不一致"


# --------------------------------------------------------------------------
# 判题流程
# --------------------------------------------------------------------------

def _truncate(text: str, limit: int = 1500) -> str:
    if len(text) <= limit:
        return text
    return text[:limit] + f"\n…（已截断，共 {len(text)} 字符）"


def judge(
    problem,
    source: str,
    time_limit_ms: int | None = None,
    memory_limit_mb: int | None = None,
    temp_root: Path | None = None,
    only_index: int | None = None,
) -> dict:
    """对一道题的全部测试点判题。返回结果字典。"""
    limit_ms = int(time_limit_ms or problem.time_limit_ms)
    limit_mb = int(memory_limit_mb or problem.memory_limit_mb)
    tests = problem.load_tests()
    if only_index is not None:
        tests = [t for t in tests if t["index"] == only_index]
    missing = [t["index"] for t in tests if not t["ready"]]
    result = {
        "verdict": "CE",
        "score": 0,
        "passed": 0,
        "total": len(tests),
        "total_score": sum(t["score"] for t in tests) if only_index is not None else problem.total_score,
        "max_time_ms": 0,
        "compile_log": "",
        "tests": [],
        "note": "",
    }
    if missing:
        result["compile_log"] = f"题库数据缺失，无法判题：测试点 {missing}"
        return result
    if not source.strip():
        result["compile_log"] = "源代码为空。"
        return result

    rule_ok, rule_msg = check_rules(problem, source)
    if not rule_ok:
        result["verdict"] = "RULE"
        result["compile_log"] = rule_msg
        return result

    temp_root = temp_root or (ROOT / "data" / "tmp")
    workdir = make_workdir(temp_root, f"judge_{problem.slug}_")
    try:
        ok, log = compile_program(problem, source, workdir)
        result["compile_log"] = log
        if not ok:
            result["verdict"] = "CE"
            return result
        exe = workdir / "main.exe"
        all_ok = True
        max_time = 0
        score = 0
        passed = 0
        for i, test in enumerate(tests):
            run = run_process(exe, test["input_path"], workdir, limit_ms, limit_mb, tag=f"t{test['index']}")
            max_time = max(max_time, run["time_ms"])
            verdict = run["verdict"]
            detail = ""
            actual = run["stdout"]
            if verdict == "OK":
                expected = test["answer_path"].read_text(encoding="utf-8", errors="replace")
                same, detail = compare(expected, actual, problem.checker)
                verdict = "AC" if same else "WA"
            else:
                expected = test["answer_path"].read_text(encoding="utf-8", errors="replace")
            item = {
                "index": test["index"],
                "score": test["score"],
                "verdict": verdict,
                "time_ms": run["time_ms"],
                "message": run["message"] or detail,
                "input": _truncate(test["input_path"].read_text(encoding="utf-8", errors="replace")),
                "expected": _truncate(expected),
                "actual": _truncate(actual),
                "stderr": _truncate(run["stderr"], 800),
            }
            result["tests"].append(item)
            if verdict == "AC":
                passed += 1
                score += test["score"]
            else:
                all_ok = False
            if not all_ok:
                for rest in tests[i + 1:]:
                    result["tests"].append(
                        {
                            "index": rest["index"],
                            "score": rest["score"],
                            "verdict": "SKIP",
                            "time_ms": 0,
                            "message": "未运行（前面已有测试点未通过）",
                            "input": "",
                            "expected": "",
                            "actual": "",
                            "stderr": "",
                        }
                    )
                break
        if all_ok:
            result["verdict"] = "AC"
        else:
            failed = next(t for t in result["tests"] if t["verdict"] not in ("AC", "SKIP"))
            result["verdict"] = failed["verdict"]
        result["score"] = score
        result["passed"] = passed
        result["max_time_ms"] = max_time
        return result
    finally:
        shutil.rmtree(workdir, ignore_errors=True)


def run_custom(
    problem,
    source: str,
    stdin_text: str,
    time_limit_ms: int | None = None,
    memory_limit_mb: int | None = None,
) -> dict:
    """自测：规范检查 + 编译 + 自定义输入运行一次。"""
    if not source.strip():
        return {"verdict": "CE", "compile_log": "源代码为空。", "stdout": "", "stderr": "", "time_ms": 0}
    rule_ok, rule_msg = check_rules(problem, source)
    if not rule_ok:
        return {"verdict": "RULE", "compile_log": rule_msg, "stdout": "", "stderr": "", "time_ms": 0, "message": rule_msg}

    limit_ms = int(time_limit_ms or problem.time_limit_ms)
    limit_mb = int(memory_limit_mb or problem.memory_limit_mb)
    temp_root = ROOT / "data" / "tmp"
    workdir = make_workdir(temp_root, f"run_{problem.slug}_")
    try:
        ok, log = compile_program(problem, source, workdir)
        if not ok:
            return {"verdict": "CE", "compile_log": log, "stdout": "", "stderr": "", "time_ms": 0}
        input_path = workdir / "input.txt"
        input_path.write_text(stdin_text, encoding="utf-8", newline="\n")
        run = run_process(workdir / "main.exe", input_path, workdir, limit_ms, limit_mb, tag="custom")
        return {
            "verdict": run["verdict"],
            "compile_log": log,
            "stdout": _truncate(run["stdout"], 8000),
            "stderr": _truncate(run["stderr"], 4000),
            "time_ms": run["time_ms"],
            "message": run["message"],
        }
    finally:
        shutil.rmtree(workdir, ignore_errors=True)
