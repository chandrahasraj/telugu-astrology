from __future__ import annotations

from app.core import constants
from app.core.astro.data import DerivedResults


class DerivationEngine:
    nakshatra_span = 360 / 27
    tithi_span = 12
    karana_span = 6

    def wrap_degrees(self, value: float) -> float:
        return value % 360

    def rasi_index(self, lon: float) -> int:
        return int(self.wrap_degrees(lon) // 30)

    def nakshatra_index(self, lon: float) -> int:
        return int(self.wrap_degrees(lon) // self.nakshatra_span)

    def pada_index(self, lon: float) -> int:
        offset = self.wrap_degrees(lon) % self.nakshatra_span
        return int(offset // (self.nakshatra_span / 4)) + 1

    def tithi_index(self, sun_lon: float, moon_lon: float) -> int:
        diff = self.wrap_degrees(moon_lon - sun_lon)
        return int(diff // self.tithi_span) + 1

    def yoga_index(self, sun_lon: float, moon_lon: float) -> int:
        total = self.wrap_degrees(moon_lon + sun_lon)
        return int(total // self.nakshatra_span) + 1

    def karana_index(self, sun_lon: float, moon_lon: float) -> int:
        diff = self.wrap_degrees(moon_lon - sun_lon)
        return int(diff // self.karana_span) + 1

    def boundary_margins(self, lon: float, span: float) -> tuple[float, float]:
        offset = self.wrap_degrees(lon) % span
        to_start = offset
        to_end = span - offset
        return to_start, to_end

    def build_warnings(
        self,
        *,
        nakshatra_margin: float,
        rasi_margin: float,
        tithi_margin: float,
        threshold: float,
    ) -> list[str]:
        warnings: list[str] = []
        if nakshatra_margin <= threshold:
            warnings.append("NEAR_BOUNDARY_NAKSHATRA")
        if rasi_margin <= threshold:
            warnings.append("NEAR_BOUNDARY_RASI")
        if tithi_margin <= threshold:
            warnings.append("NEAR_BOUNDARY_TITHI")
        return warnings

    def derive_results(
        self,
        *,
        sun_lon: float,
        moon_lon: float,
        ascendant_lon: float,
        warning_threshold: float,
    ) -> DerivedResults:
        janma_idx = self.rasi_index(moon_lon)
        lagna_idx = self.rasi_index(ascendant_lon)
        nak_idx = self.nakshatra_index(moon_lon)
        pada = self.pada_index(moon_lon)
        tithi_idx = self.tithi_index(sun_lon, moon_lon)
        yoga_idx = self.yoga_index(sun_lon, moon_lon)
        karana_idx = self.karana_index(sun_lon, moon_lon)

        rasi_to_start, rasi_to_end = self.boundary_margins(moon_lon, 30)
        nak_to_start, nak_to_end = self.boundary_margins(moon_lon, self.nakshatra_span)

        tithi_diff = self.wrap_degrees(moon_lon - sun_lon)
        tithi_to_start, tithi_to_end = self.boundary_margins(tithi_diff, self.tithi_span)

        warnings = self.build_warnings(
            nakshatra_margin=min(nak_to_start, nak_to_end),
            rasi_margin=min(rasi_to_start, rasi_to_end),
            tithi_margin=min(tithi_to_start, tithi_to_end),
            threshold=warning_threshold,
        )

        return DerivedResults(
            janma_rasi=constants.RASI[janma_idx],
            nakshatra=constants.NAKSHATRA[nak_idx],
            pada=pada,
            tithi=constants.TITHI[tithi_idx - 1],
            yoga=constants.YOGA[yoga_idx - 1],
            karana=constants.KARANA[(karana_idx - 1) % len(constants.KARANA)],
            lagna_rasi=constants.RASI[lagna_idx],
            boundary_margins_deg={
                "nakshatra_to_end": nak_to_end,
                "rasi_to_end": rasi_to_end,
                "tithi_to_end": tithi_to_end,
            },
            warnings=warnings,
        )
