from __future__ import annotations

import sqlite3
from pathlib import Path

WORKSPACE = Path(__file__).resolve().parent
DATA_DIR = WORKSPACE / "data"
DB_PATH = DATA_DIR / "knowledge.db"

SAMPLE_DOCS = [
    (
        "sigil-001",
        "Sigil Overview",
        "research",
        "Sigil is a local-first memory experiment for AI workflows. It separates recall from the chat thread and stores working knowledge in a searchable local database.",
    ),
    (
        "sigil-002",
        "Portable Memory",
        "architecture",
        "The protocol treats memory as a portable layer. A fresh machine can bootstrap sample data, run recall queries, and verify that local memory retrieval works without remote services.",
    ),
    (
        "sigil-003",
        "Workflow Notes",
        "operations",
        "The alpha preview is intentionally small. It demonstrates workflow memory recall, synthetic knowledge generation, and local verification before larger replication and synchronization layers are added.",
    ),
]


def main() -> int:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    if DB_PATH.exists():
        DB_PATH.unlink()

    with sqlite3.connect(DB_PATH) as conn:
        conn.execute(
            """
            CREATE TABLE documents (
                doc_id TEXT PRIMARY KEY,
                title TEXT NOT NULL,
                category TEXT NOT NULL
            )
            """
        )
        conn.execute(
            """
            CREATE TABLE chunks (
                rowid INTEGER PRIMARY KEY AUTOINCREMENT,
                doc_id TEXT NOT NULL,
                chunk_text TEXT NOT NULL
            )
            """
        )
        conn.execute(
            """
            CREATE VIRTUAL TABLE chunks_fts
            USING fts5(chunk_text, content='chunks', content_rowid='rowid')
            """
        )

        for doc_id, title, category, chunk_text in SAMPLE_DOCS:
            conn.execute(
                "INSERT INTO documents (doc_id, title, category) VALUES (?, ?, ?)",
                (doc_id, title, category),
            )
            cur = conn.execute(
                "INSERT INTO chunks (doc_id, chunk_text) VALUES (?, ?)",
                (doc_id, chunk_text),
            )
            rowid = cur.lastrowid
            conn.execute(
                "INSERT INTO chunks_fts (rowid, chunk_text) VALUES (?, ?)",
                (rowid, chunk_text),
            )
        conn.commit()

    print(f"Created sample knowledge DB at {DB_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
