from playwright.sync_api import Page

from utils.logger import get_logger


logger = get_logger(__name__)


class BasePage:
    """Common behavior shared by concrete Page Object classes.

    The class stores a Playwright ``Page`` instance.  Concrete pages inherit
    this behavior instead of duplicating navigation and browser access code.
    This is a small use of inheritance, not a second abstraction layer for
    every possible browser action.
    """

    def __init__(self, page: Page) -> None:
        """Bind the page object to an existing Playwright page."""

        self.page = page
        logger.info("[POM] Initialized %s", self.__class__.__name__)

    def open(self, path: str = "/") -> None:
        """Navigate to ``path`` using the context's configured base URL."""

        logger.info("[ACTION] Navigating to %s", path)
        self.page.goto(path)

    def wait_for_loaded(self) -> None:
        """Wait until the document has reached the DOMContentLoaded state."""

        logger.info("[ACTION] Waiting for DOM content to load")
        self.page.wait_for_load_state("domcontentloaded")

