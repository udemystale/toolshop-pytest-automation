from pages.home_page import HomePage
from utils.logger import get_logger


logger = get_logger(__name__)


def test_home_displays_products(page) -> None:
    """Verify the catalogue shell and at least one product are visible."""

    logger.info("[TEST START] Executing home catalogue test")
    home = HomePage(page)
    home.open()

    logger.info("[ASSERTION] Verifying catalogue heading and products")
    assert page.get_by_role("heading", name="Practice Software Testing - Toolshop").is_visible()
    assert home.product_links().count() > 0
    logger.info("[TEST END] Home catalogue test completed")


def test_product_search_filters_results(page) -> None:
    """Verify a search returns a product whose name matches the term."""

    logger.info("[TEST START] Executing product search test")
    home = HomePage(page)
    home.open()
    home.search_for("hammer")

    logger.info("[ASSERTION] Verifying search results")
    assert home.product_links().count() > 0
    assert "hammer" in home.product_links().first.inner_text().lower()
    logger.info("[TEST END] Product search test completed")

