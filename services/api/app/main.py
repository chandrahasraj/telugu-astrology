from __future__ import annotations

import logging

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes import router
from app.core.astro.engine import DerivationEngine
from app.core.astro.swe import SwissEphemerisCalculator
from app.core.config import settings
from app.core.geo import DatabaseConfig, GeoCacheRepository, NominatimClient, NominatimGeocoder, SqliteDatabase
from app.core.time import TimezoneResolver
from app.services.birth_service import BirthComputeService

logging.basicConfig(level=logging.INFO)

app = FastAPI(title="Telugu Astrology API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router)

database = SqliteDatabase(
    DatabaseConfig(
        path=settings.geocode_cache_path,
        schema_path=settings.geocode_schema_path,
    )
)
geo_cache = GeoCacheRepository(database)
nominatim_client = NominatimClient(user_agent=settings.geocode_user_agent)
geocoder = NominatimGeocoder(geo_cache, nominatim_client)
tz_resolver = TimezoneResolver()
astro = SwissEphemerisCalculator()
derivation_engine = DerivationEngine()
app.state.birth_service = BirthComputeService(
    geocoder=geocoder,
    tz_resolver=tz_resolver,
    astro=astro,
    derivation_engine=derivation_engine,
)


@app.get("/")
async def root() -> dict[str, str]:
    return {"status": "ok"}
