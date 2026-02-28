from fastapi import APIRouter, Request
from fastapi_app.core.limiter import limiter
from .schemas import ParticipantSchema

router = APIRouter()

@router.post("/send_form")
@limiter.limit("7/day")
async def send_form(request: Request, participant: ParticipantSchema):
    return participant