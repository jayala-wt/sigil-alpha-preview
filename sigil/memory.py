"""Read-only recall helpers for the portable Sigil install bundle."""

from __future__ import annotations

import os
import re
import sqlite3
from pathlib import Path

WORKSPACE = Path(__file__).resolve().parents[1]


def resolve_data_dir() -> Path:
    raw = os.environ.get("SIGIL_DATA_DIR")
    if raw:
        path = Path(raw).expanduser()
        if not path.is_absolute():
            path = (WORKSPACE / path).resolve()
        return path
    return WORKSPACE / "data"


def resolve_db_path() -> Path:
    return resolve_data_dir() / "knowledge.db"


def _sanitize_fts(query: str) -> str:
    cleaned = re.sub(r"[^\w\s]", " ", query).strip()
    return " ".join(cleaned.split()) or query


def recall(query: str, limit: int = 5, db_path: str | Path | None = None) -> list[dict]:
    """Return top FTS5 matches from the local knowledge DB."""
    path = Path(db_path) if db_path is not None else resolve_db_path()
    if not path.exists():
        raise FileNotFoundError(f"knowledge DB not found at {path}")

    safe_query = _sanitize_fts(query)
    with sqlite3.connect(str(path)) as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute(
            """
            SELECT d.doc_id,
                   d.title,
                   d.category,
                   SUBSTR(c.chunk_text, 1, 200) AS snippet
            FROM chunks_fts f
            JOIN chunks c ON c.rowid = f.rowid
            JOIN documents d ON d.doc_id = c.doc_id
            WHERE chunks_fts MATCH ?
            LIMIT ?
            """,
            (safe_query, limit),
        ).fetchall()
    return [dict(row) for row in rows]
