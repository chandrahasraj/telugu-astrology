from __future__ import annotations

import sqlite3
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class DatabaseConfig:
    path: Path
    schema_path: Path


class SqliteDatabase:
    def __init__(self, config: DatabaseConfig) -> None:
        self._config = config
        self._config.path.parent.mkdir(parents=True, exist_ok=True)
        self._init_schema()

    def _connect(self) -> sqlite3.Connection:
        return sqlite3.connect(self._config.path)

    def _init_schema(self) -> None:
        schema_sql = self._config.schema_path.read_text(encoding="utf-8")
        with self._connect() as conn:
            conn.executescript(schema_sql)

    def fetch_one(self, query: str, params: tuple) -> tuple | None:
        with self._connect() as conn:
            return conn.execute(query, params).fetchone()

    def execute(self, query: str, params: tuple) -> None:
        with self._connect() as conn:
            conn.execute(query, params)
