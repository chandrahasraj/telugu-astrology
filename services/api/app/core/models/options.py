from __future__ import annotations

from pydantic import BaseModel, Field


class Options(BaseModel):
    ayanamsa: str = Field(default="LAHIRI")
    node_type: str = Field(default="MEAN")
    include_planets: bool = Field(default=True)
    debug: bool = Field(default=False)
    timezone_override: str | None = Field(default=None)
