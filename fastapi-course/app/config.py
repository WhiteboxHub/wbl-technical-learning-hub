"""Application settings loaded from environment variables or .env."""

from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Central configuration for the Student Management API."""

    app_name: str = "Student Management API"
    app_version: str = "1.0.0"
    environment: str = "development"
    debug: bool = True
    auto_seed: bool = True

    host: str = "0.0.0.0"
    port: int = 8000

    # Defaults to SQLite for Modules 1-4; set MySQL URL for Module 5+ / Docker
    database_url: str = "sqlite:///./students.db"

    # Leave empty for in-memory fallback; set redis://... for Module 8+ / Docker
    redis_url: str = ""
    cache_ttl_seconds: int = 60

    secret_key: str = "dev-secret-key-change-before-production"
    jwt_algorithm: str = "HS256"
    access_token_expire_minutes: int = 30
    api_key: str = "dev-service-api-key"

    cors_origins: str = "http://localhost:3000,http://127.0.0.1:3000,http://localhost:8000"
    rate_limit_requests: int = 60
    rate_limit_window_seconds: int = 60

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    @property
    def cors_origins_list(self) -> list[str]:
        return [origin.strip() for origin in self.cors_origins.split(",") if origin.strip()]


@lru_cache
def get_settings() -> Settings:
    """Return cached settings instance."""
    return Settings()
