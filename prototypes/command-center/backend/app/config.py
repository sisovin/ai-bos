"""Prototype configuration from environment. No secrets have defaults."""
import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    database_url: str
    section_timeout_ms: int = 1500
    request_deadline_ms: int = 4000
    list_cap: int = 10
    usage_enabled: bool = False


def load() -> Settings:
    return Settings(
        database_url=os.environ["AIBOS_APP_DATABASE_URL"],
        section_timeout_ms=int(os.environ.get("CC_SECTION_TIMEOUT_MS", "1500")),
        request_deadline_ms=int(os.environ.get("CC_REQUEST_DEADLINE_MS", "4000")),
    )
