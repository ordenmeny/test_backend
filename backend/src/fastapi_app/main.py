from fastapi import FastAPI
from uvicorn.middleware.proxy_headers import ProxyHeadersMiddleware

from fastapi_app.api.router import router
from fastapi_app.core.limiter import limiter
import uvicorn
from slowapi.middleware import SlowAPIMiddleware
from fastapi_app.core.register_handlers import register_exception_handlers

app = FastAPI()

app.state.limiter = limiter
app.add_middleware(SlowAPIMiddleware)
app.add_middleware(ProxyHeadersMiddleware, trusted_hosts="127.0.0.1")

app.include_router(router)
register_exception_handlers(app)

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
    )
