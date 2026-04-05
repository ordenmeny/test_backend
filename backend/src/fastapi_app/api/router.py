from fastapi import APIRouter, Request
from fastapi_app.core.limiter import limiter
from .responses import ex_response
from .schemas import ParticipantSchema
from fastapi_app.core import slowapi_limit

router = APIRouter(prefix="/api")

@router.post("/send_form", responses=ex_response)
@limiter.limit(slowapi_limit)
async def send_form(request: Request, participant: ParticipantSchema):
    return participant


@router.post("/check_data")
async def send_form(request: Request):
    return {
        "client_host": request.client.host if request.client else None,
        "x_forwarded_for": request.headers.get("X-Forwarded-For"),
        "x_real_ip": request.headers.get("x-real-ip"),
    }