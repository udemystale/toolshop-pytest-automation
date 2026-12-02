from collections.abc import Mapping
from typing import Any

import requests

from utils.logger import get_logger


logger = get_logger(__name__)


class BaseClient:
    """Small shared wrapper around a :class:`requests.Session`.

    A session reuses HTTP connections across calls.  Child API clients provide
    domain-specific methods while this class owns URL joining, timeout policy,
    headers and resource cleanup.
    """

    def __init__(self, base_url: str, timeout: float = 20.0) -> None:
        """Create a client for ``base_url`` with a request timeout in seconds."""

        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.session = requests.Session()

    def request(self, method: str, path: str, **kwargs: Any) -> requests.Response:
        """Send one request and return the raw Requests response.

        The method intentionally does not call ``raise_for_status``: tests may
        need to assert expected 4xx responses.  Each test decides whether a
        response status is expected or erroneous.
        """

        headers: Mapping[str, str] = kwargs.pop("headers", {})
        logger.info("[API] %s %s", method.upper(), path)
        response = self.session.request(
            method,
            f"{self.base_url}/{path.lstrip('/')}",
            headers=dict(headers),
            timeout=self.timeout,
            **kwargs,
        )
        logger.info("[API] Response status %s", response.status_code)
        return response

    def close(self) -> None:
        """Release the underlying HTTP connection pool."""

        self.session.close()

