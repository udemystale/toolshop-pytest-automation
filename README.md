
# Toolshop – Hybrid Test Automation Framework

A scalable and maintainable test automation framework for the Practice Software Testing (Toolshop) application, built using Python, Pytest, Playwright and REST API testing.

The project demonstrates modern software quality engineering practices, reusable automation architecture, cross-browser testing and continuous testing through GitHub Actions.

## Application Under Test

- **Web Application:** https://practicesoftwaretesting.com/
- **API Documentation:** https://api.practicesoftwaretesting.com/api/documentation
- **Application Type:** E-commerce

## Project Objectives

- Develop a scalable hybrid UI and API automation framework.
- Implement the Page Object Model (POM) design pattern.
- Automate critical end-to-end business workflows.
- Enable data-driven and parallel test execution.
- Implement reusable Pytest fixtures and utilities.
- Integrate automated testing with GitHub Actions.
- Generate comprehensive test execution reports.
- Follow industry-standard software quality engineering practices.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Programming language |
| Pytest | Test automation framework |
| Playwright | Web UI automation |
| Requests | REST API testing |
| Pydantic | API schema validation |
| Faker | Dynamic test data generation |
| Pytest-xdist | Parallel test execution |
| Pytest-HTML | HTML reporting |
| Allure | Advanced test reporting |
| Ruff | Code quality and linting |
| Docker | Containerized execution |
| GitHub Actions | CI/CD integration |
| Git | Version control |

## Framework Features

- Page Object Model architecture
- Hybrid UI, API and end-to-end testing
- Cross-browser testing: Chromium, Firefox and WebKit
- Data-driven testing and parametrization
- Environment-specific configuration
- Reusable fixtures and utilities
- Dynamic test data generation
- Parallel test execution
- API response and schema validation
- Centralized logging and error handling
- Screenshots, videos and traces on failure
- Secure credential management using GitHub Secrets
- Automated test reporting
- Continuous integration through GitHub Actions
- Docker-based execution

## Test Coverage

| Module | Test scenarios |
|---|---|
| Authentication | Valid and invalid login, logout |
| Registration | Account creation and field validation |
| Products | Product listing and product details |
| Search | Keyword-based product search |
| Filters | Category, brand and price filtering |
| Sorting | Price and alphabetical sorting |
| Shopping Cart | Add, update and remove products |
| Checkout | Address, payment and order confirmation |
| User Account | Profile and order history |
| REST API | Authentication, CRUD and schema validation |
| End-to-End | Complete customer purchase workflows |

## CI/CD Pipeline

The GitHub Actions pipeline is designed to support:

- Automated execution on code pushes.
- Pull request validation.
- Scheduled regression testing.
- Manual workflow execution.
- Static code analysis using Ruff.
- Independent UI and API test jobs.
- Cross-browser test execution.
- Test report and failure artifact publishing.
- Quality gates for pull requests.

## Test Reporting

The framework will provide:

- HTML test execution reports
- Allure test reports
- JUnit XML reports
- Screenshots on failure
- Playwright execution traces
- Video recordings of failed tests
- Execution logs

> Status note: the feature and reporting lists above describe the target
> roadmap. The currently implemented baseline is the settings module, Pytest
> hooks/fixtures, Chromium-capable Playwright UI smoke tests, the Products API
> client, console logging, and VS Code debugging. See the roadmap below.

## Documentation

- [Framework architecture](docs/FRAMEWORK_ARCHITECTURE.md)
- [Execution flow](docs/EXECUTION_FLOW.md)
- [Fixture lifecycle](docs/FIXTURE_LIFECYCLE.md)
- [Python concepts](docs/PYTHON_CONCEPTS.md)
- [Playwright concepts](docs/PLAYWRIGHT_CONCEPTS.md)
- [Senior SDET interview questions](docs/INTERVIEW_QUESTIONS.md)
- [CI/CD workflow](docs/CI_CD_WORKFLOW.md)

## Current execution

```powershell
python -m pip install -r requirements.txt
python -m playwright install chromium
python -m pytest -s -v
```

The default tests are safe smoke checks against the public demo application.
Mutation tests should require an explicit `RUN_MUTATIONS=true` opt-in.

## Parallel execution

Parallel execution is intentionally opt-in:

```powershell
python -m pytest -n auto
python -m pytest -n 2 --dist loadfile
```

Each xdist worker is a separate Python process. Session-scoped fixtures such as
Playwright and the browser are therefore created once per worker, while the
function-scoped page remains isolated per test. Use unique remote test data for
mutation tests; parallel workers do not isolate shared server-side accounts.

## Development Roadmap

- [x] Repository and project initialization
- [x] Python environment and dependency configuration
- [x] Pytest framework setup
- [x] Page Object Model implementation
- [x] UI smoke test automation
- [x] API smoke test automation
- [x] Fixture and interview documentation
- [ ] Failure screenshots, videos and traces
- [ ] Full UI regression and purchase workflow
- [ ] GitHub Actions workflow
