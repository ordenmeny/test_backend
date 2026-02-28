from fastapi_app.core.config import settings

REDIS_PASSWORD = settings.REDIS_PASSWORD
fastapi_docker = settings.fastapi_docker
slowapi_limit = settings.slowapi_limit

__all__ = [
    "REDIS_PASSWORD",
    "fastapi_docker",
    "slowapi_limit",
]