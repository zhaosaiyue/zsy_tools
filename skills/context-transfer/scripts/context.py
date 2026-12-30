"""Short-lived local task summaries for Codex."""
import argparse
import json
import os
from pathlib import Path
import secrets
import sqlite3
import sys
import time


def main():
    parser = argparse.ArgumentParser()
    commands = parser.add_subparsers(dest="action", required=True)
    commands.add_parser("list")
    save = commands.add_parser("save")
    save.add_argument("name")
    save.add_argument("version", nargs="?")
    for action in ("read", "delete"):
        commands.add_parser(action).add_argument("version")
    args = parser.parse_args()

    if args.action == "save":
        body = sys.stdin.read().strip()
        if not body or not args.name.strip():
            parser.error("任务名和摘要不能为空")

    os.umask(0o077)
    root = Path("/private/tmp") / f"codex-handoff-{os.getuid()}"
    root.mkdir(mode=0o700, exist_ok=True)
    info = root.lstat()
    if root.is_symlink() or info.st_uid != os.getuid() or info.st_mode & 0o077:
        sys.exit("暂存目录不安全")

    with sqlite3.connect(root / "tasks.db") as db:
        db.execute("PRAGMA secure_delete=ON")
        db.execute("BEGIN IMMEDIATE")
        db.execute("""CREATE TABLE IF NOT EXISTS tasks (
            name TEXT PRIMARY KEY, version TEXT UNIQUE, created INTEGER,
            workspace TEXT, body TEXT)""")
        now = int(time.time())
        db.execute("DELETE FROM tasks WHERE created <= ?", (now - 7 * 86400,))
        if args.action == "list":
            rows = db.execute("""SELECT name, version, datetime(created,'unixepoch','localtime'),
                                 workspace FROM tasks ORDER BY created DESC""")
            result = json.dumps([dict(name=n, id=v, time=t, workspace=w)
                                 for n, v, t, w in rows], ensure_ascii=False)
        elif args.action == "save":
            current = db.execute("SELECT version FROM tasks WHERE name=?", (args.name,)).fetchone()
            if (current[0] if current else None) != args.version:
                sys.exit("任务重名或版本已变化，请重新查看列表")
            result = secrets.token_hex(8)
            db.execute("INSERT OR REPLACE INTO tasks VALUES (?,?,?,?,?)",
                       (args.name, result, now, os.getcwd(), body))
        elif args.action == "read":
            row = db.execute("SELECT body FROM tasks WHERE version=?", (args.version,)).fetchone()
            result = row[0] if row else None
        else:
            deleted = db.execute("DELETE FROM tasks WHERE version=?", (args.version,))
            result = "已清理" if deleted.rowcount else None
    if result is None:
        sys.exit("记录不存在、已过期或版本已变化")
    print(result)


if __name__ == "__main__":
    main()
