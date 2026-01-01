from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Settings:
    app_name: str = "telugu-astrology-api"
    ephe_path: Path = Path("./data/ephe")
    geocode_cache_path: Path = Path("./data/geocode_cache.sqlite")
    geocode_schema_path: Path = Path("./app/core/geo/schema.sql")
    geocode_user_agent: str = "telugu-astrology/0.1"
    boundary_warning_deg: float = 0.1


settings = Settings()
