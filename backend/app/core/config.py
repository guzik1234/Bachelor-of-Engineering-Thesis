from functools import lru_cache

from pydantic import field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    database_url: str = "postgresql+psycopg2://learnpath:learnpath@localhost:5432/learnpath"

    jwt_secret_key: str = "change-me-to-a-random-secret"
    jwt_algorithm: str = "HS256"
    jwt_expire_minutes: int = 1440

    groq_api_key: str = ""
    groq_model: str = "openai/gpt-oss-120b"

    frontend_origin: str = "http://localhost:3000"

    # Set to false where outbound SMTP isn't available (e.g. Render's free
    # tier blocks SMTP ports): new accounts are then verified on registration.
    email_verification_required: bool = True

    smtp_host: str = "smtp.gmail.com"
    smtp_port: int = 465
    smtp_username: str = ""
    smtp_password: str = ""
    smtp_from_email: str = ""

    @field_validator("database_url")
    @classmethod
    def _normalize_database_url(cls, value: str) -> str:
        # Hosting providers (Render, Heroku...) hand out postgres:// or
        # postgresql:// URLs; SQLAlchemy needs the explicit psycopg2 driver
        # (and no longer accepts the postgres:// alias at all).
        for prefix in ("postgres://", "postgresql://"):
            if value.startswith(prefix):
                return "postgresql+psycopg2://" + value[len(prefix):]
        return value


@lru_cache
def get_settings() -> Settings:
    return Settings()
