from __future__ import annotations

from pydantic import BaseModel, Field

from app.core.models.options import Options


class BirthRequest(BaseModel):
    first_name: str
    last_name: str
    dob: str
    tob: str
    place: str
    options: Options = Field(default_factory=Options)
