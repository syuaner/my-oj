"""本地 HTTP 服务：静态页面 + JSON API。仅用标准库，零依赖。"""

from __future__ import annotations

import json
import mimetypes
import threading
import time
import traceback
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote, urlparse

from . import judge
from .problems import ROOT, Bank, ProblemError, validate
from .store import Store

STATIC_DIR = ROOT / "static"
MAX_BODY = 2 * 1024 * 1024


class App:
    def __init__(self, bank: Bank | None = None, store: Store | None = None):
        self.lock = threading.RLock()
        self.bank = bank or Bank()
        self.store = store or Store()
        self.judge_slots = threading.Semaphore(3)

    def reload_bank(self) -> int:
        with self.lock:
            fresh = Bank()
            self.bank = fresh
            return len(fresh.problems)


def make_handler(app: App):
    class Handler(BaseHTTPRequestHandler):
        server_version = "C-OJ/1.0"

        # ---------- 工具 ----------

        def log_message(self, fmt: str, *args):  # 安静一点，只记错误
            pass

        def _send_json(self, payload, status: int = 200) -> None:
            body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(body)

        def _send_bytes(self, body: bytes, content_type: str, status: int = 200) -> None:
            self.send_response(status)
            self.send_header("Content-Type", content_type)
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(body)

        def _error(self, message: str, status: int = 400, **extra) -> None:
            self._send_json({"ok": False, "error": message, **extra}, status)

        def _read_json(self) -> dict:
            length = int(self.headers.get("Content-Length") or 0)
            if length <= 0:
                return {}
            if length > MAX_BODY:
                raise ValueError("请求体过大")
            raw = self.rfile.read(length)
            try:
                return json.loads(raw.decode("utf-8"))
            except (UnicodeDecodeError, json.JSONDecodeError) as exc:
                raise ValueError(f"JSON 解析失败: {exc}")

        # ---------- 路由 ----------

        def do_GET(self):  # noqa: N802
            parsed = urlparse(self.path)
            path = unquote(parsed.path)
            try:
                if path.startswith("/api/"):
                    self._api_get(path)
                else:
                    self._static(path)
            except Exception as exc:  # pragma: no cover
                traceback.print_exc()
                self._error(f"服务器内部错误: {exc}", 500)

        def do_POST(self):  # noqa: N802
            parsed = urlparse(self.path)
            path = unquote(parsed.path)
            try:
                body = self._read_json()
                if path == "/api/submit":
                    self._submit(body)
                elif path == "/api/run":
                    self._run(body)
                elif path == "/api/reset":
                    if not body.get("confirm"):
                        return self._error("需要 confirm=true 才能清空进度", 400)
                    app.store.reset_progress()
                    self._send_json({"ok": True})
                elif path == "/api/reload":
                    count = app.reload_bank()
                    self._send_json({"ok": True, "problems": count})
                else:
                    self._error("未知接口", 404)
            except ValueError as exc:
                self._error(str(exc), 400)
            except Exception as exc:  # pragma: no cover
                traceback.print_exc()
                self._error(f"服务器内部错误: {exc}", 500)

        # ---------- API ----------

        def _api_get(self, path: str) -> None:
            parts = [p for p in path.split("/") if p]
            if path == "/api/health":
                return self._send_json({"ok": True, "time": time.time()})
            if path == "/api/meta":
                return self._send_json(self._meta_payload())
            if path == "/api/problems":
                return self._send_json(self._problems_payload())
            if path == "/api/progress":
                return self._send_json({"ok": True, "progress": app.store.progress()})
            if path == "/api/solutions":
                docs = [
                    ROOT / "docs" / "ACM经典十题题解.md",
                    ROOT / "docs" / "ACM进阶十题题解.md",
                    ROOT / "docs" / "ACM-qsort两题题解.md",
                ]
                parts = [d.read_text(encoding="utf-8") for d in docs if d.exists()]
                if not parts:
                    return self._error("题解文件不存在", 404)
                return self._send_json({
                    "ok": True,
                    "title": "ACM 经典题解（a01–a22）",
                    "markdown": "\n\n---\n\n".join(parts),
                })
            if len(parts) >= 3 and parts[1] == "problem":
                slug = parts[2]
                try:
                    problem = app.bank.get(slug)
                except KeyError:
                    return self._error("题目不存在", 404)
                return self._send_json({"ok": True, "problem": problem.public()})
            if len(parts) == 3 and parts[1] == "submissions":
                slug = parts[2]
                return self._send_json(
                    {"ok": True, "submissions": app.store.list_submissions(slug)}
                )
            if len(parts) == 4 and parts[1] == "submission":
                record = app.store.submission(parts[2], parts[3])
                if not record:
                    return self._error("提交记录不存在", 404)
                return self._send_json({"ok": True, "submission": record})
            return self._error("未知接口", 404)

        def _meta_payload(self) -> dict:
            return {
                "ok": True,
                "version": "1.0.0",
                "gcc": judge.gcc_version(),
                "problem_count": len(app.bank.problems),
                "chapters": app.bank.chapters(),
                "progress": app.store.progress(),
            }

        def _problems_payload(self) -> dict:
            return {
                "ok": True,
                "chapters": app.bank.chapters(),
                "progress": app.store.progress(),
            }

        def _submit(self, body: dict) -> None:
            slug = (body.get("slug") or "").strip()
            code = body.get("code") or ""
            if not slug:
                return self._error("缺少 slug")
            try:
                problem = app.bank.get(slug)
            except KeyError:
                return self._error("题目不存在", 404)
            with app.judge_slots:
                result = judge.judge(problem, code)
            record = app.store.add_submission(slug, code, result)
            self._send_json({"ok": True, "submission": record, "progress": app.store.progress()})

        def _run(self, body: dict) -> None:
            slug = (body.get("slug") or "").strip()
            code = body.get("code") or ""
            stdin_text = body.get("stdin") or ""
            if not slug:
                return self._error("缺少 slug")
            try:
                problem = app.bank.get(slug)
            except KeyError:
                return self._error("题目不存在", 404)
            with app.judge_slots:
                result = judge.run_custom(problem, code, stdin_text)
            self._send_json({"ok": True, "result": result})

        # ---------- 静态文件 ----------

        def _static(self, path: str) -> None:
            if path in ("/", ""):
                rel = "index.html"
            elif path.startswith("/static/"):
                rel = path[len("/static/"):]
            else:
                rel = path.lstrip("/")
            target = (STATIC_DIR / rel).resolve()
            try:
                target.relative_to(STATIC_DIR.resolve())
            except ValueError:
                return self._error("非法路径", 403)
            if not target.is_file():
                if "." not in Path(rel).name:
                    target = STATIC_DIR / "index.html"
                else:
                    return self._error("文件不存在", 404)
            content_type = mimetypes.guess_type(str(target))[0] or "application/octet-stream"
            if content_type.startswith("text/") or content_type in (
                "application/javascript", "application/json",
            ):
                content_type += "; charset=utf-8"
            self._send_bytes(target.read_bytes(), content_type)

    return Handler


def serve(host: str = "127.0.0.1", port: int = 8081, app: App | None = None) -> None:
    app = app or App()
    handler = make_handler(app)
    httpd = ThreadingHTTPServer((host, port), handler)
    httpd.daemon_threads = True
    url = f"http://{host}:{port}/"
    print("=" * 56)
    print("  C-OJ  ·  C 语言知识点题库与判题平台")
    print(f"  已加载题目: {len(app.bank.problems)} 道")
    print(f"  打开浏览器访问: {url}")
    print("  按 Ctrl+C 停止服务")
    print("=" * 56)
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n已停止。")
    finally:
        httpd.server_close()


def main(argv: list[str] | None = None) -> None:
    import argparse

    parser = argparse.ArgumentParser(description="C-OJ 本地判题平台")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8081)
    args = parser.parse_args(argv)
    serve(args.host, args.port)
