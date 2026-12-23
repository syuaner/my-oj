"""提交记录与学习进度（本地 JSON 存储，无需数据库）。"""

from __future__ import annotations

import json
import os
import threading
import time
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
SUBMISSION_DIR = DATA_DIR / "submissions"
STATE_PATH = DATA_DIR / "state.json"

# 平台目录之外的进度备份：即使 data/ 被误删，重启后也能自动恢复
BACKUP_DIR = Path(os.environ.get("LOCALAPPDATA") or Path.home()) / "CPP-OJ"
BACKUP_PATH = BACKUP_DIR / "progress-backup.json"


class Store:
    def __init__(self, data_dir: Path = DATA_DIR):
        self.data_dir = data_dir
        self.submission_dir = data_dir / "submissions"
        self.state_path = data_dir / "state.json"
        self.backup_path = BACKUP_PATH
        self.lock = threading.RLock()
        self.data_dir.mkdir(parents=True, exist_ok=True)
        self.submission_dir.mkdir(parents=True, exist_ok=True)
        self.state = self._load_state()
        self._save_state()  # 同步写入 data/ 与平台外的备份

    # ---------- 基础 ----------

    def _load_state(self) -> dict:
        default = {"accepted": {}, "attempts": {}, "history": [], "created_at": _now_iso()}
        if self.state_path.exists():
            try:
                data = json.loads(self.state_path.read_text(encoding="utf-8"))
            except (json.JSONDecodeError, OSError):
                data = None
            if isinstance(data, dict):
                for key, value in default.items():
                    data.setdefault(key, value)
                return data

        # data/ 被删或损坏时，从平台外的备份恢复
        if self.backup_path.exists():
            try:
                data = json.loads(self.backup_path.read_text(encoding="utf-8"))
            except (json.JSONDecodeError, OSError):
                data = None
            if isinstance(data, dict):
                for key, value in default.items():
                    data.setdefault(key, value)
                return data
        return default

    def _save_state(self) -> None:
        payload = json.dumps(self.state, ensure_ascii=False, indent=2)
        tmp = self.state_path.with_suffix(".tmp")
        tmp.write_text(payload, encoding="utf-8")
        tmp.replace(self.state_path)
        try:
            self.backup_path.parent.mkdir(parents=True, exist_ok=True)
            backup_tmp = self.backup_path.with_suffix(".tmp")
            backup_tmp.write_text(payload, encoding="utf-8")
            backup_tmp.replace(self.backup_path)
        except OSError:
            # 备份失败不应影响正常判题与保存
            pass

    # ---------- 提交 ----------

    def add_submission(self, slug: str, source: str, result: dict) -> dict:
        with self.lock:
            submission_id = time.strftime("%Y%m%d-%H%M%S-") + uuid.uuid4().hex[:6]
            record = {
                "id": submission_id,
                "slug": slug,
                "created_at": _now_iso(),
                "verdict": result["verdict"],
                "score": result["score"],
                "passed": result["passed"],
                "total": result["total"],
                "max_time_ms": result.get("max_time_ms", 0),
                "source": source,
                "compile_log": result.get("compile_log", ""),
                "tests": result.get("tests", []),
            }
            slug_dir = self.submission_dir / slug
            slug_dir.mkdir(parents=True, exist_ok=True)
            (slug_dir / f"{submission_id}.json").write_text(
                json.dumps(record, ensure_ascii=False, indent=2), encoding="utf-8"
            )
            self.state["history"].append(
                {
                    "id": submission_id,
                    "slug": slug,
                    "created_at": record["created_at"],
                    "verdict": record["verdict"],
                    "score": record["score"],
                }
            )
            self.state["history"] = self.state["history"][-500:]
            self.state["attempts"][slug] = int(self.state["attempts"].get(slug, 0)) + 1
            if record["verdict"] == "AC":
                self.state["accepted"].setdefault(slug, record["created_at"])
            self._save_state()
            return record

    def submission(self, slug: str, submission_id: str) -> dict | None:
        path = self.submission_dir / slug / f"{submission_id}.json"
        if not path.exists():
            return None
        return json.loads(path.read_text(encoding="utf-8"))

    def list_submissions(self, slug: str, limit: int = 30) -> list[dict]:
        slug_dir = self.submission_dir / slug
        if not slug_dir.exists():
            return []
        items = []
        for path in sorted(slug_dir.glob("*.json"), reverse=True)[:limit]:
            try:
                data = json.loads(path.read_text(encoding="utf-8"))
            except (json.JSONDecodeError, OSError):
                continue
            items.append(
                {
                    "id": data.get("id"),
                    "created_at": data.get("created_at"),
                    "verdict": data.get("verdict"),
                    "score": data.get("score"),
                    "passed": data.get("passed"),
                    "total": data.get("total"),
                }
            )
        return items

    def latest_source(self, slug: str) -> str | None:
        items = self.list_submissions(slug, limit=1)
        if not items:
            return None
        record = self.submission(slug, items[0]["id"])
        return record.get("source") if record else None

    # ---------- 进度 ----------

    def progress(self) -> dict:
        with self.lock:
            return {
                "accepted": dict(self.state["accepted"]),
                "attempts": dict(self.state["attempts"]),
                "history": list(self.state["history"][-50:]),
            }

    def reset_progress(self) -> None:
        with self.lock:
            self.state = {"accepted": {}, "attempts": {}, "history": [], "created_at": _now_iso()}
            self._save_state()


def _now_iso() -> str:
    return time.strftime("%Y-%m-%dT%H:%M:%S%z")
