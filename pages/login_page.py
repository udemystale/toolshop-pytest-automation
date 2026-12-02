from playwright.sync_api import Page

from pages.base_page import BasePage
from utils.logger import get_logger


logger = get_logger(__name__)


class LoginPage(BasePage):
    """Page Object for the login form.

    Credentials are represented by locators only; this class never logs or
    hardcodes credential values.
    """

    def __init__(self, page: Page) -> None:
        """Create accessible locators for the login form controls."""

        super().__init__(page)
        self.email = page.get_by_label("Email address")
        self.password = page.get_by_label("Password")
        self.submit = page.get_by_role("button", name="Login")

    def open(self) -> None:
        """Navigate to the application's login route."""

        logger.info("[ACTION] Navigating to login page")
        self.page.goto("/auth/login")

