# Fixture Lifecycle

```mermaid
flowchart TD
    P[playwright - session scope] --> B[browser - session scope]
    B --> W[page - function scope]
    A[products_api - function scope]
```

## Actual fixtures

### `playwright`

This session-scoped fixture starts one Playwright driver. The `with
sync_playwright()` context manager guarantees cleanup. Its `yield` value is
injected into `browser`.

### `browser`

It depends on `playwright`, so Pytest sets that fixture up first. It dynamically
selects `settings.browser`, launches one browser per session, yields it, and
closes it during session teardown.

### `page`

This default function-scoped fixture depends on `browser`. For every test that
requests `page`, it creates a fresh browser context and page. The context
isolates cookies, local storage, permissions, and other state.

### `products_api`

This function-scoped fixture is independent of the browser graph. It creates a
`ProductsApi` client for one test and closes its `requests.Session` afterward.

## Actual order

For a UI test:

```text
setup:    pytest_configure -> pytest_sessionstart -> playwright -> browser -> page -> test
teardown: page -> browser (after last user) -> playwright -> pytest_sessionfinish
```

For an API test, only `products_api` is created and closed. Browser fixtures are
not created because no dependency requests them.

Pytest uses dependency resolution and scope rules. Declaration order is not the
algorithm. A wider-scoped fixture should not depend on a narrower-scoped one.

## `return` versus `yield`

```python
def value_fixture():
    return value       # no post-test cleanup block

def resource_fixture():
    resource = create_resource()
    yield resource     # injected into the test
    resource.close()   # runs after the test, including after failures
```

There are no `autouse=True` fixtures in this repository. An autouse fixture
would apply automatically to every test in its scope and should remain small
because it hides dependencies.

With `pytest-xdist`, each worker is a separate process. Session fixtures run once
per worker, so each worker gets its own Playwright driver and browser. Remote
accounts and data still need unique values or locking; xdist does not isolate a
shared server.

Run parallel tests explicitly:

```powershell
python -m pytest -n auto
python -m pytest -n 2 --dist loadfile
```

The project keeps serial execution as the default because it is easier to debug
and safer for shared public test data.

