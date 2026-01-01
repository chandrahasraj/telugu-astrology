from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from zoneinfo import ZoneInfo

from timezonefinder import TimezoneFinder


class TimezoneError(Exception):
    pass


@dataclass(frozen=True)
class TimeResult:
    tz_name: str
    local_dt: datetime
    utc_dt: datetime


class TimezoneResolver:
    def __init__(self, finder: TimezoneFinder | None = None) -> None:
        self._finder = finder or TimezoneFinder()

    def resolve_from_coordinates(self, lat: float, lon: float, local_dt: datetime) -> TimeResult:
        tz_name = self._finder.timezone_at(lat=lat, lng=lon)
        if not tz_name:
            raise TimezoneError("Unable to resolve timezone")
        return self.resolve_from_timezone(tz_name, local_dt)

    def resolve_from_timezone(self, tz_name: str, local_dt: datetime) -> TimeResult:
        try:
            zone = ZoneInfo(tz_name)
        except Exception as exc:  # noqa: BLE001
            raise TimezoneError("Invalid timezone override") from exc
        local_with_zone = local_dt.replace(tzinfo=zone)
        utc_dt = local_with_zone.astimezone(ZoneInfo("UTC"))
        return TimeResult(tz_name=tz_name, local_dt=local_with_zone, utc_dt=utc_dt)
