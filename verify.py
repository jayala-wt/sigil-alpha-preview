from __future__ import annotations

import json
import sqlite3
import sys
from pathlib import Path

from sigil.memory import recall, resolve_db_path

WORKSPACE = Path(__file__).resolve().parent
DB_PATH = resolve_db_path()
QUERIES = ["sigil", "memory", "workflow"]


def main() -> int:
    if not DB_PATH.exists():
        print("knowledge DB not found", file=sys.stderr)
        return 2

    with sqlite3.connect(DB_PATH) as conn:
        count = conn.execute("SELECT COUNT(*) FROM chunks").fetchone()[0]
    if count < 3:
        print("knowledge DB too small", file=sys.stderr)
        return 2

    results = []
    failures = 0
    for query in QUERIES:
        hits = recall(query, limit=3, db_path=DB_PATH)
        results.append({"query": query, "hits": len(hits)})
        if not hits:
            failures += 1

    report = {
        "workspace": str(WORKSPACE),
        "db_path": str(DB_PATH),
        "db_chunks": count,
        "queries": results,
        "verify_status": "pass" if failures == 0 else "fail",
    }
    print(json.dumps(report, indent=2))
    return 0 if failures == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
