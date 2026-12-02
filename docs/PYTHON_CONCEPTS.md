# Python Concepts Used by the Framework

## Type hints

`Page`, `Browser`, `Generator[Page, None, None]`, `Response`, and `str | int`
document expected values for readers and static analysis. Type hints do not
perform runtime validation by themselves.

## Inheritance

`HomePage(BasePage)` and `LoginPage(BasePage)` inherit the shared `page` field
and `open` behavior. `ProductsApi(BaseClient)` inherits HTTP request and close
behavior. The children are specialized versions of the parent concepts.

## Encapsulation

`BaseClient` hides URL joining and the Requests session. Tests call
`products_api.list_products()` instead of assembling URLs and sessions. Page
objects similarly hide locator details behind user actions.

## Dataclasses and immutability

`Settings` is a dataclass. `frozen=True` prevents accidental attribute changes
after construction and communicates that configuration is read-only during a
test run.

## Generators

Fixtures use `yield` to expose a resource to Pytest and continue afterward for
teardown. The function pauses at `yield`, then resumes after the test finishes.

## Context managers

```python
with sync_playwright() as instance:
    yield instance
```

The context manager centralizes cleanup. Even if a test fails, control returns
through the context manager's exit path.

## Exception handling

The framework does not catch broad exceptions inside tests. An unexpected
exception should fail the test and preserve the traceback. Resource cleanup is
handled by fixture teardown and context managers. The API client returns raw
responses because negative tests may need to assert those statuses.

## SOLID examples

- Single Responsibility: `ProductsApi` owns product routes; `BaseClient` owns
  transport; tests own assertions.
- Open/Closed: `UsersApi(BaseClient)` could add user routes without changing
  transport code.
- Liskov Substitution: concrete page objects retain the shared `BasePage`
  behavior.
- Interface Segregation: clients expose small domain methods, not one huge tool.
- Dependency Inversion: tests depend on injected `Page` and API fixtures rather
  than constructing infrastructure themselves.

