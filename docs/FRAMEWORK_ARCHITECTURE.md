# Framework Architecture

This repository is a small hybrid automation framework for the Practice Software
Testing Toolshop application. It currently contains a UI smoke layer and a REST
API smoke layer. The architecture is intentionally small: each layer has one
responsibility, and a new abstraction should be added only when a real test
needs it.

```mermaid
flowchart LR
    T[Tests] --> F[conftest.py fixtures and hooks]
    F --> S[config/settings.py]
    F --> L[utils/logger.py]
    T --> P[Page Objects]
    P --> B[BasePage]
    P --> PW[Playwright browser]
    T --> A[API clients]
    A --> R[Requests Session]
    PW --> APP[Toolshop web app]
    R --> API[Toolshop REST API]
    G[GitHub Actions / VS Code] --> T
    T --> REP[Pytest reports and CI logs]
```

| Component | Responsibility | Current implementation |
|---|---|---|
| Test cases | Express behavior and assertions | `tests/ui/test_home.py`, `tests/api/test_products_api.py` |
| `conftest.py` | Register hooks and reusable fixtures | Playwright, browser, page, API client |
| Settings | Read environment-controlled runtime values | `config/settings.py` |
| Base page | Share the injected `Page` and navigation | `pages/base_page.py` |
| Page objects | Encapsulate locators and user actions | `pages/home_page.py`, `pages/login_page.py` |
| API clients | Encapsulate HTTP operations | `api/base_client.py`, `api/products_api.py` |
| Logger | Provide consistent terminal/CI messages | `utils/logger.py` |

## Design decisions

- `Page` is injected by a fixture instead of created inside a test. Every test
  gets a fresh browser context without knowing browser startup details.
- Page objects expose actions such as `search_for`, not CSS details.
- `BaseClient` owns HTTP-session mechanics; `ProductsApi` owns product routes.
- Settings are immutable after import. Environment variables stay outside source
  code, which is safer for CI credentials.
- The framework does not add service, repository, or factory layers until real
  tests demonstrate duplication that those layers would reduce.

