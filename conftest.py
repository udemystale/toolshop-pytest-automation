from collections.abc import Generator

import pytest
from playwright.sync_api import Browser, BrowserContext, Page, Playwright, sync_playwright

from api.products_api import ProductsApi
from config.settings import settings
from utils.logger import configure_logging, get_logger


logger = get_logger(__name__)


def pytest_configure(config: pytest.Config) -> None:
    """Configure console logging before collection and fixture setup begin."""

    configure_logging()
    logger.info("[CONFIG] Loading environment configuration")


def pytest_sessionstart(session: pytest.Session) -> None:
    """Log the beginning of the Pytest session."""

    logger.info("[SESSION] Pytest session started")


def pytest_sessionfinish(session: pytest.Session, exitstatus: int) -> None:
    """Log the final Pytest exit status after all teardown has completed."""

    logger.info("[SESSION] Pytest session completed with exit status %s", exitstatus)


@pytest.fixture(scope="session")
def playwright() -> Generator[Playwright, None, None]:
    """Start one Playwright driver for the entire test session.

    The context manager guarantees driver cleanup if setup or a test raises.
    ``yield`` separates setup (before the yield) from teardown (after it).
    """

    logger.info("[FIXTURE SETUP] Initializing Playwright")
    with sync_playwright() as instance:
        yield instance
    logger.info("[FIXTURE TEARDOWN] Playwright driver stopped")


@pytest.fixture(scope="session")
def browser(playwright: Playwright) -> Generator[Browser, None, None]:
    """Launch one browser process after the ``playwright`` fixture is ready."""

    browser_type = getattr(playwright, settings.browser)
    logger.info("[FIXTURE SETUP] Launching %s browser", settings.browser)
    instance = browser_type.launch(headless=settings.headless, slow_mo=settings.slow_mo)
    yield instance
    logger.info("[FIXTURE TEARDOWN] Closing browser")
    instance.close()


@pytest.fixture
def page(browser: Browser) -> Generator[Page, None, None]:
    """Create an isolated context and page for each test function.

    Function scope prevents cookies, local storage and browser state leaking
    from one test to another.  The dependency on ``browser`` means Pytest
    resolves and sets up ``playwright`` -> ``browser`` -> ``page`` first.
    """

    logger.info("[FIXTURE SETUP] Creating browser context")
    context: BrowserContext = browser.new_context(base_url=settings.app_url)
    logger.info("[FIXTURE SETUP] Creating page")
    page = context.new_page()
    page.set_default_timeout(settings.default_timeout_ms)
    yield page
    logger.info("[FIXTURE TEARDOWN] Closing page and browser context")
    context.close()


@pytest.fixture
def products_api() -> Generator[ProductsApi, None, None]:
    """Create one API client per test and close it after the test completes."""

    logger.info("[FIXTURE SETUP] Creating Products API client")
    client = ProductsApi(settings.api_url)
    yield client
    logger.info("[FIXTURE TEARDOWN] Closing Products API client")
    client.close()


def pytest_collection_modifyitems(config: pytest.Config, items: list[pytest.Item]) -> None:
    """Skip tests marked ``mutation`` unless explicitly opted in.

    This collection hook runs after Pytest has discovered tests and before test
    execution.  It protects the public demo environment from accidental writes.
    """

    if settings.run_mutations:
        return
    skip_mutations = pytest.mark.skip(reason="Mutation tests require RUN_MUTATIONS=true")
    for item in items:
        if "mutation" in item.keywords:
            item.add_marker(skip_mutations)

