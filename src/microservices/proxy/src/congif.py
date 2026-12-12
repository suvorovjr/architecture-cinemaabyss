from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class RoutingSettings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    port: int = Field(default=8000, ge=1024)
    gradual_migration: bool = False
    monolith_url: str = "http://monolith:8080"
    movies_service_url: str = "http://movies-service:8081"
    events_service_url: str = "http://events-service:8082"
    movies_migration_percent: int = Field(default=0, ge=0, le=100)


class Settings:
    routing: RoutingSettings = RoutingSettings()


settings = Settings()
