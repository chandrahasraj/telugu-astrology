from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class DerivedResults:
    janma_rasi: dict
    nakshatra: dict
    pada: int
    tithi: dict
    yoga: dict
    karana: dict
    lagna_rasi: dict
    boundary_margins_deg: dict[str, float]
    warnings: list[str]
