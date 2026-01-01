from __future__ import annotations

from dataclasses import dataclass

import swisseph as swe

from app.core.config import settings
from app.core.errors import AstroCalculationError


@dataclass(frozen=True)
class AstroResult:
    jd_ut: float
    longitudes: dict[str, float]
    ascendant_deg: float


class SwissEphemerisCalculator:
    def __init__(self) -> None:
        swe.set_ephe_path(str(settings.ephe_path))
        swe.set_sid_mode(swe.SIDM_LAHIRI, 0, 0)

    def _calc_body(self, jd_ut: float, body: int) -> float:
        flags = swe.FLG_SIDEREAL
        try:
            position, _retflag = swe.calc_ut(jd_ut, body, flags)
        except swe.Error as exc:
            raise AstroCalculationError(\"Swiss Ephemeris calculation failed\") from exc
        lon = position[0]
        return lon % 360

    def compute(
        self,
        *,
        jd_ut: float,
        include_planets: bool,
        node_type: str,
        house_system: str,
        lat: float,
        lon: float,
    ) -> AstroResult:
        body_map = {
            "sun": swe.SUN,
            "moon": swe.MOON,
        }
        if include_planets:
            body_map.update(
                {
                    "mercury": swe.MERCURY,
                    "venus": swe.VENUS,
                    "mars": swe.MARS,
                    "jupiter": swe.JUPITER,
                    "saturn": swe.SATURN,
                }
            )

        longitudes: dict[str, float] = {}
        for name, body in body_map.items():
            longitudes[name] = self._calc_body(jd_ut, body)

        if node_type == "MEAN":
            rahu = self._calc_body(jd_ut, swe.MEAN_NODE)
        else:
            rahu = self._calc_body(jd_ut, swe.TRUE_NODE)
        ketu = (rahu + 180) % 360
        longitudes.update({"rahu": rahu, "ketu": ketu})

        house_flag = swe.FLG_SIDEREAL
        try:
            _cusps, ascmc = swe.houses_ex(jd_ut, lat, lon, house_system, house_flag)
        except swe.Error as exc:
            raise AstroCalculationError(\"Swiss Ephemeris house calculation failed\") from exc
        ascendant = ascmc[0] % 360

        return AstroResult(jd_ut=jd_ut, longitudes=longitudes, ascendant_deg=ascendant)
