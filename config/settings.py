"""Environment-driven settings for the Toolshop test suite.

Configuration is read when this module is imported.  Environment variables are
the deployment boundary: local developers can use ``.env``/VS Code settings,
while CI can inject values through GitHub Actions secrets and variables.
"""

import os
from dataclasses import dataclass
from pathlib import Path


ROOT_DIR = Path(__file__).resolve().parents[1]


def _as_bool(value: str | None, default: bool = False) -> bool:
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "yes", "on"}


@dataclass(frozen=True)
class Settings:
    """Immutable runtime settings shared by fixtures and clients.

    ``frozen=True`` prevents a test from accidentally changing global
    configuration after the Pytest session has started.  Defaults keep the
    smoke suite runnable against the public demo application.
    """

    app_url: str = os.getenv("APP_URL", "https://practicesoftwaretesting.com")
    api_url: str = os.getenv("API_URL", "https://api.practicesoftwaretesting.com")
    browser: str = os.getenv("BROWSER", "chromium")
    headless: bool = _as_bool(os.getenv("HEADLESS"), True)
    slow_mo: int = int(os.getenv("SLOW_MO", "0"))
    default_timeout_ms: int = int(os.getenv("DEFAULT_TIMEOUT_MS", "10000"))
    run_mutations: bool = _as_bool(os.getenv("RUN_MUTATIONS"), False)
    test_user_email: str = os.getenv("TEST_USER_EMAIL", "")
    test_user_password: str = os.getenv("TEST_USER_PASSWORD", "")
    log_level: str = os.getenv("LOG_LEVEL", "INFO")

    @property
    def api_docs_url(self) -> str:
        """Return the human-facing API documentation URL."""

        return f"{self.api_url}/api/documentation"


settings = Settings()

