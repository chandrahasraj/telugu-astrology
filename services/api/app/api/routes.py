from __future__ import annotations

import logging
from uuid import uuid4

from fastapi import APIRouter, HTTPException

from app.core.errors import AstroCalculationError, InvalidDateTimeError
from app.core.models import BirthRequest, BirthResponse
from app.services.birth_service import BirthComputeService, GeocodeError, TimezoneError

logger = logging.getLogger("telugu-astrology")

router = APIRouter(prefix="/v1")


@router.post("/compute/birth", response_model=BirthResponse)
async def compute_birth(payload: BirthRequest) -> BirthResponse:
    request_id = str(uuid4())
    service: BirthComputeService = router.app.state.birth_service

    try:
        result = service.compute(payload, request_id=request_id)
    except InvalidDateTimeError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except GeocodeError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc
    except TimezoneError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc
    except AstroCalculationError as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc

    logger.info(\"compute_birth\", extra={\"request_id\": request_id})
    return result.response


@router.post("/telemetry")
async def telemetry_stub() -> dict[str, str]:
    return {"status": "ok"}
