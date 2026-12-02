# Execution Flow

Run the suite from the project directory:

```powershell
python -m pytest -s -v
```

```mermaid
sequenceDiagram
    participant CLI as pytest command
    participant Pytest
    participant C as conftest.py
    participant PW as Playwright
    participant App as Toolshop
    CLI->>Pytest: collect tests
    Pytest->>C: pytest_configure()
    C->>C: configure logging and settings
    Pytest->>C: pytest_sessionstart()
    Pytest->>C: pytest_collection_modifyitems()
    Pytest->>C: resolve fixture dependencies
    C->>PW: playwright fixture starts driver
    C->>PW: browser launches browser
    C->>PW: page creates context and page
    PW->>App: test navigates and searches
    App-->>PW: rendered catalogue
    Pytest->>C: page/context teardown
    Pytest->>C: browser and driver teardown
    Pytest->>C: pytest_sessionfinish()
```

Collection discovers tests before fixtures are created. The collection hook can
mark tests before execution; it does not launch a browser or call the API.

For `test_home_displays_products(page)`, Pytest recursively resolves `page`'s
dependency on `browser`, then `browser`'s dependency on `playwright`. Setup
therefore follows dependency and scope rules, not source declaration order.

If a test fails, generator-fixture teardown still runs. The browser context,
browser, and Playwright context manager are cleanup boundaries. The API client
returns raw `Response` objects so a test can assert expected 4xx responses too.

