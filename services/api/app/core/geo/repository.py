from __future__ import annotations

from dataclasses import dataclass

from app.core.geo.db import SqliteDatabase


@dataclass(frozen=True)
class GeoResult:
    lat: float
    lon: float
    display_name: str


class GeoCacheRepository:
    def __init__(self, db: SqliteDatabase) -> None:
        self._db = db

    def get(self, place: str) -> GeoResult | None:
        row = self._db.fetch_one(
            "SELECT lat, lon, display_name FROM geocode_cache WHERE place = ?",
            (place,),
        )
        if row is None:
            return None
        return GeoResult(lat=row[0], lon=row[1], display_name=row[2] or "")

    def set(self, place: str, result: GeoResult) -> None:
        self._db.execute(
            """
            INSERT OR REPLACE INTO geocode_cache (place, lat, lon, display_name)
            VALUES (?, ?, ?, ?)
            """,
            (place, result.lat, result.lon, result.display_name),
        )
