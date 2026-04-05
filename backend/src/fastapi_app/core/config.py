from pydantic_settings import BaseSettings, SettingsConfigDict
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent.parent


class Settings(BaseSettings):
    REDIS_PASSWORD: str
    fastapi_docker: bool = True  # Работает ли fastapi-приложение через Docker
    slowapi_limit: str = "3/10minute"  # 3 запроса каждые 10 минут

    model_config = SettingsConfigDict(
        env_file=BASE_DIR / ".env",
        env_file_encoding="utf-8",
        extra="ignore",
        env_nested_delimiter="__",
    )


settings = Settings()
