from slowapi import Limiter
from slowapi.util import get_remote_address
from fastapi_app.core.config import settings

# I`m so sorry for this bad quality code, but I`m lazy to image better desision...
if not settings.fastapi_docker:
    limiter = Limiter(
        key_func=get_remote_address,
        storage_uri=f"redis://:{settings.REDIS_PASSWORD}@localhost:6379",
    )
else:
    limiter = Limiter(
        key_func=get_remote_address,
        storage_uri=f"redis://:{settings.REDIS_PASSWORD}@redis:6379",
    )
