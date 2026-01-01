from __future__ import annotations

import logging
from dataclasses import dataclass
from datetime import datetime

import swisseph as swe

from app.core.astro.engine import DerivationEngine
from app.core.astro.swe import SwissEphemerisCalculator
from app.core.config import settings
from app.core.errors import InvalidDateTimeError
from app.core.geo import GeocodeError, NominatimGeocoder
from app.core.models import BirthRequest, BirthResponse, DebugResult
from app.core.time import TimezoneError, TimezoneResolver
from app.core.utils.hash import hash_name

logger = logging.getLogger("telugu-astrology")


@dataclass(frozen=True)
class BirthServiceResult:
    response: BirthResponse
    request_id: str


class BirthComputeService:
    def __init__(
        self,
        *,
        geocoder: NominatimGeocoder,
        tz_resolver: TimezoneResolver,
        astro: SwissEphemerisCalculator,
        derivation_engine: DerivationEngine,
    ) -> None:
        self._geocoder = geocoder
        self._tz_resolver = tz_resolver
        self._astro = astro
        self._derivation = derivation_engine

    def _parse_local_datetime(self, dob: str, tob: str) -> datetime:
        try:
            return datetime.strptime(f"{dob} {tob}", "%Y-%m-%d %H:%M")
        except ValueError as exc:
            raise InvalidDateTimeError("Invalid date/time format") from exc

    def compute(self, payload: BirthRequest, request_id: str) -> BirthServiceResult:
        local_dt = self._parse_local_datetime(payload.dob, payload.tob)

        geo = self._geocoder.geocode(payload.place)
        if payload.options.timezone_override:
            time_result = self._tz_resolver.resolve_from_timezone(payload.options.timezone_override, local_dt)
        else:
            time_result = self._tz_resolver.resolve_from_coordinates(geo.lat, geo.lon, local_dt)

        utc_dt = time_result.utc_dt
        jd_ut = swe.julday(
            utc_dt.year,
            utc_dt.month,
            utc_dt.day,
            utc_dt.hour + utc_dt.minute / 60 + utc_dt.second / 3600,
        )

        astro_result = self._astro.compute(
            jd_ut=jd_ut,
            include_planets=payload.options.include_planets,
            node_type=payload.options.node_type,
            house_system="W",
            lat=geo.lat,
            lon=geo.lon,
        )

        derived = self._derivation.derive_results(
            sun_lon=astro_result.longitudes["sun"],
            moon_lon=astro_result.longitudes["moon"],
            ascendant_lon=astro_result.ascendant_deg,
            warning_threshold=settings.boundary_warning_deg,
        )

        debug: DebugResult | None = None
        if payload.options.debug:
            debug = DebugResult(
                boundary_margins_deg=derived.boundary_margins_deg,
                warnings=derived.warnings,
            )
            logger.info(
                "debug_compute",
                extra={
                    "request_id": request_id,
                    "name_hash": hash_name(payload.first_name, payload.last_name),
                    "lat": geo.lat,
                    "lon": geo.lon,
                    "tz": time_result.tz_name,
                    "utc": utc_dt.isoformat(),
                    "profile": {
                        "ayanamsa": payload.options.ayanamsa,
                        "node_type": payload.options.node_type,
                    },
                    "derived": {
                        "janma_rasi": derived.janma_rasi,
                        "nakshatra": derived.nakshatra,
                        "tithi": derived.tithi,
                    },
                },
            )

        response = BirthResponse(
            input_normalized={
                "dob": payload.dob,
                "tob_local": payload.tob,
                "place": payload.place,
                "lat": geo.lat,
                "lon": geo.lon,
                "tz": time_result.tz_name,
                "local_datetime": time_result.local_dt.isoformat(),
                "utc_datetime": utc_dt.isoformat(),
            },
            profile={
                "calculation_method": "DRIK_SWISS_EPHEMERIS",
                "ayanamsa": payload.options.ayanamsa,
                "node_type": payload.options.node_type,
                "house_system": "WHOLE_SIGN_FOR_DISPLAY",
            },
            raw={
                "jd_ut": astro_result.jd_ut,
                "sidereal_longitudes_deg": astro_result.longitudes,
                "ascendant_deg": astro_result.ascendant_deg,
            },
            derived={
                "janma_rasi": derived.janma_rasi,
                "nakshatra": derived.nakshatra,
                "pada": derived.pada,
                "tithi": derived.tithi,
                "yoga": derived.yoga,
                "karana": derived.karana,
                "lagna_rasi": derived.lagna_rasi,
            },
            debug=debug,
        )
        return BirthServiceResult(response=response, request_id=request_id)


__all__ = [
    "BirthComputeService",
    "BirthServiceResult",
    "GeocodeError",
    "TimezoneError",
]
