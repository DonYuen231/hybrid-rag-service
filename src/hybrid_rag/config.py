"""Settings read from environment variables (and a local .env file)."""

from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    database_url: str = "postgresql://rag:rag@localhost:5432/rag"
    redis_url: str = "redis://localhost:6379/0"
    # Seconds to wait on each dependency before calling it down.
    dependency_timeout: float = 2.0


@lru_cache
def get_settings() -> Settings:
    return Settings()
