from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import httpx


class GeocodeError(Exception):
    pass


@dataclass(frozen=True)
class GeocodePayload:
    lat: float
    lon: float
    display_name: str


class NominatimClient:
    def __init__(self, *, user_agent: str, base_url: str = "https://nominatim.openstreetmap.org") -> None:
        self._base_url = base_url
        self._user_agent = user_agent

    def lookup(self, place: str) -> GeocodePayload:
        response = httpx.get(
            f"{self._base_url}/search",
            params={"q": place, "format": "json", "limit": 1},
            headers={"User-Agent": self._user_agent},
            timeout=10.0,
        )
        if response.status_code != 200:
            raise GeocodeError(f"Geocode request failed: {response.status_code}")
        payload: list[dict[str, Any]] = response.json()
        if not payload:
            raise GeocodeError("No results for place")
        data = payload[0]
        return GeocodePayload(
            lat=float(data["lat"]),
            lon=float(data["lon"]),
            display_name=str(data.get("display_name", "")),
        )
