from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse
from slowapi.errors import RateLimitExceeded


def register_exception_handlers(app: FastAPI):
    @app.exception_handler(RateLimitExceeded)
    async def rate_limit_error(
        request: Request,
        exc: RateLimitExceeded,
    ):
        return JSONResponse(
            status_code=status.HTTP_429_TOO_MANY_REQUESTS,
            content={
                "detail": "Too many requests"
            }
        )
