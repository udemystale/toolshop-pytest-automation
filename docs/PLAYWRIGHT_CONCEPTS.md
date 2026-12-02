# Playwright Concepts

## Browser, context, and page

```text
Playwright driver -> Browser process -> BrowserContext -> Page/tab
```

- The Playwright driver is the automation library connection.
- A browser is the Chromium/Firefox/WebKit process.
- A context is an isolated browser profile.
- A page is a tab inside a context.

This framework shares the expensive browser at session scope but creates a fresh
context and page per test. That balances speed with isolation.

## Auto-waiting

Playwright locators wait for actionability conditions such as visibility,
enabled state, and stable position before actions. This is why the framework
uses `get_by_role` and `get_by_label` rather than `time.sleep`. Auto-waiting does
not remove the need for a correct locator or an appropriate assertion timeout.

## Locator strategy

1. Accessible roles and names: `get_by_role("button", name="Search")`.
2. Labels: `get_by_label("Email address")`.
3. Stable application attributes or URLs.
4. CSS only when no stronger contract is available.

The product-card CSS locator is currently a pragmatic route-based locator:
`a[href^='/product/']`. A stable test id would be a stronger contract if the
application provides one.

## Traces, video, and screenshots

The current fixture does not yet enable artifacts. A later CI enhancement can
create contexts with video/trace directories and take a screenshot in a failure
hook, then publish those directories as workflow artifacts. It should be added
with a clear retention policy because artifacts can become large.

