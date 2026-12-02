# Senior SDET Interview Questions and Answers

## Why use `conftest.py`?

It is Pytest's discovery point for shared fixtures and hooks. Tests request
`page` or `products_api` by parameter name, and Pytest injects the matching
fixture.

## What is the fixture order for a UI test?

`playwright` is created first because `browser` depends on it; `browser` is
created before `page`; then the test runs. Teardown reverses the dependency
direction. Scope and dependencies determine order, not source declaration order.

## Why is `page` function-scoped but `browser` session-scoped?

Browser startup is expensive, so one browser is reused. Contexts and pages hold
test state, so they are recreated per test to prevent leakage.

## Why use `yield` in fixtures?

It gives Pytest a resource during the test and resumes afterward for cleanup.
`return` is appropriate when no teardown is required.

## How would you add parametrization?

```python
import pytest

@pytest.mark.parametrize("term", ["hammer", "pliers"])
def test_search_returns_matching_product(page, term):
    ...
```

Each parameter becomes a test case with separate function-scoped fixtures.

## How would you parallelize this framework?

Install `pytest-xdist`, then run `pytest -n auto`. Each worker is a process with
its own session fixtures. Avoid shared mutable accounts and use unique data or
worker-aware namespaces for mutation tests.

## Why POM?

POM separates test intent from locator mechanics. The test says what behavior
matters while `HomePage.search_for` knows how to fill and submit the form.

## How are SOLID principles visible?

Transport is in `BaseClient`, product routes are in `ProductsApi`, UI actions
are in page objects, and assertions remain in tests. These boundaries make a
new API resource or page easier to add without editing unrelated code.

## How does Playwright handle waits?

Playwright locators automatically wait for actionability and use a protocol
designed for modern async applications. Explicit waits should be reserved for a
real state transition that cannot be expressed by a locator or assertion.

## How are credentials protected?

`Settings` reads environment variables. Credentials should come from a local
`.env` excluded by `.gitignore` or GitHub Actions secrets; they must never be
logged. The current smoke suite does not require credentials.

## What would you improve next?

Add failure screenshots/traces, schema models, login and cart page objects,
mutation opt-in tests, and a GitHub Actions workflow incrementally. Each change
should have a focused test and a documented runtime assumption.

