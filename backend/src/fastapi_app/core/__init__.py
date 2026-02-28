from fastapi_app.core.config import settings

redis_password = settings.redis_password
fastapi_docker = settings.fastapi_docker
slowapi_limit = settings.slowapi_limit

__all__ = [
    "redis_password",
    "fastapi_docker",
    "slowapi_limit",
]