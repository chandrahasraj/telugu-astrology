from __future__ import annotations

from app.core.geo.client import NominatimClient
from app.core.geo.repository import GeoCacheRepository, GeoResult


class NominatimGeocoder:
    def __init__(self, cache: GeoCacheRepository, client: NominatimClient) -> None:
        self._cache = cache
        self._client = client

    def geocode(self, place: str) -> GeoResult:
        place_key = place.strip().lower()
        cached = self._cache.get(place_key)
        if cached:
            return cached

        payload = self._client.lookup(place)
        result = GeoResult(lat=payload.lat, lon=payload.lon, display_name=payload.display_name)
        self._cache.set(place_key, result)
        return result
