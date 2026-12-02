from playwright.sync_api import Locator, Page

from pages.base_page import BasePage
from utils.logger import get_logger


logger = get_logger(__name__)


class HomePage(BasePage):
    """Page Object for the Toolshop product catalogue.

    Locators are kept with the page behavior so tests express business intent
    (for example, ``search_for``) instead of implementation details.
    """

    search_input = "input[placeholder='Search']"
    search_button = "button:has-text('Search')"
    sort_select = "select[aria-label='sort']"
    product_cards = "a[href^='/product/']"

    def __init__(self, page: Page) -> None:
        """Create catalogue locators from the injected Playwright page."""

        super().__init__(page)
        self.search = page.get_by_role("textbox", name="Search")
        self.sort = page.get_by_role("combobox", name="sort")

    def product_links(self) -> Locator:
        """Return all product-card links currently rendered on the page."""

        return self.page.locator(self.product_cards)

    def search_for(self, term: str) -> None:
        """Search the catalogue for ``term`` and submit the search form."""

        logger.info("[ACTION] Searching products for term '%s'", term)
        self.search.fill(term)
        self.page.get_by_role("button", name="Search", exact=True).click()

    def select_sort(self, label: str) -> None:
        """Select a visible catalogue sort option by its accessible label."""

        logger.info("[ACTION] Selecting product sort '%s'", label)
        self.sort.select_option(label=label)

