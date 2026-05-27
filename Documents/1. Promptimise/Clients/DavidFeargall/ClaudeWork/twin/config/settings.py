"""Application settings loaded from environment variables."""

from enum import Enum
from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings


class EntityContext(str, Enum):
    GLENBORN = "glenborn"
    DIN = "din"
    DI = "di"
    DIVF = "divf"
    PERSONAL = "personal"


class Settings(BaseSettings):
    # Claude API
    anthropic_api_key: str
    default_model: str = "claude-sonnet-4-20250514"
    complex_model: str = "claude-opus-4-20250514"

    # Airtable
    airtable_pat: str
    airtable_base_id: str = "app0P2B4Nmqp1QMQN"

    # Google OAuth
    google_client_id: str = ""
    google_client_secret: str = ""
    google_redirect_uri: str = "http://localhost:8000/auth/google/callback"

    # WordPress
    wordpress_url: str = ""
    wordpress_user: str = ""
    wordpress_app_password: str = ""

    # SendGrid
    sendgrid_api_key: str = ""

    # Voice
    deepgram_api_key: str = ""
    elevenlabs_api_key: str = ""

    # Vector store
    pinecone_api_key: str = ""
    pinecone_environment: str = ""

    # Agent config
    agent_session_ttl_hours: int = 12
    briefing_generation_hour: int = 6
    briefing_timezone: str = "America/New_York"
    log_level: str = "INFO"

    # Sync intervals (seconds)
    high_change_sync_interval: int = Field(default=7200, description="Waves, Deals, Candidates")
    stable_sync_interval: int = Field(default=14400, description="Companies, Clients, Positions, Tags")

    model_config = {"env_file": ".env", "env_file_encoding": "utf-8"}

    def validate_credentials(self) -> dict[str, bool]:
        """Check which integrations have valid (non-empty) credentials."""
        return {
            "anthropic": bool(self.anthropic_api_key),
            "airtable": bool(self.airtable_pat),
            "google": bool(self.google_client_id and self.google_client_secret),
            "wordpress": bool(self.wordpress_url and self.wordpress_app_password),
            "sendgrid": bool(self.sendgrid_api_key),
            "voice": bool(self.deepgram_api_key),
            "vector": bool(self.pinecone_api_key),
        }


@lru_cache
def get_settings() -> Settings:
    return Settings()
