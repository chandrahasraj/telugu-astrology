from __future__ import annotations

from pydantic import BaseModel


class InputNormalized(BaseModel):
    dob: str
    tob_local: str
    place: str
    lat: float
    lon: float
    tz: str
    local_datetime: str
    utc_datetime: str


class Profile(BaseModel):
    calculation_method: str
    ayanamsa: str
    node_type: str
    house_system: str


class RawResult(BaseModel):
    jd_ut: float
    sidereal_longitudes_deg: dict[str, float]
    ascendant_deg: float


class DerivedItem(BaseModel):
    index: int
    name_en: str
    name_te: str | None = None
    paksha: str | None = None


class DerivedResult(BaseModel):
    janma_rasi: DerivedItem
    nakshatra: DerivedItem
    pada: int
    tithi: DerivedItem
    yoga: DerivedItem
    karana: DerivedItem
    lagna_rasi: DerivedItem


class DebugResult(BaseModel):
    boundary_margins_deg: dict[str, float]
    warnings: list[str]


class BirthResponse(BaseModel):
    input_normalized: InputNormalized
    profile: Profile
    raw: RawResult
    derived: DerivedResult
    debug: DebugResult | None = None
