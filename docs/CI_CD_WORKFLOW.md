# CI/CD Workflow

The repository currently contains the local framework and debug configuration;
it does not yet contain a committed GitHub Actions workflow. This is the
intended execution contract for the next implementation increment.

```mermaid
flowchart TD
    PR[Push or pull request] --> Checkout[Checkout repository]
    Checkout --> Python[Install supported Python]
    Python --> Deps[Install requirements]
    Deps --> Browsers[Install Playwright browser]
    Browsers --> Lint[Run Ruff]
    Lint --> Tests[Run Pytest]
    Tests --> Report[Publish JUnit/HTML results]
    Tests --> Artifacts[Publish traces/screenshots on failure]
```

`APP_URL`, `API_URL`, `BROWSER`, `HEADLESS`, and timeout values are safe
configuration variables. User credentials must be injected as masked secrets.
`RUN_MUTATIONS` should remain `false` for pull requests unless a protected test
environment and cleanup strategy are available.

## Quality gates

1. Dependency installation succeeds.
2. Ruff reports no blocking issues.
3. API smoke tests pass.
4. Chromium UI smoke tests pass.
5. Mutation and cross-browser suites run only in explicitly configured jobs.

## Reporting

The declared `pytest-html` dependency supports an HTML report, and Pytest can
emit JUnit XML with `--junitxml=reports/junit.xml`. The logging setup keeps
lifecycle messages in job logs. Artifact publishing should be enabled when the
corresponding fixture hooks are implemented.

