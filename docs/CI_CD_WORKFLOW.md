# CI/CD Workflow

The GitHub Actions workflow is implemented in
`.github/workflows/automation.yml`. It validates code quality, API smoke tests,
and Chromium UI smoke tests on pull requests and pushes to `main`.

```mermaid
flowchart TD
    PR[Push or pull request] --> Checkout[Checkout repository]
    Checkout --> Python[Install supported Python]
    Python --> Deps[Install requirements]
    Deps --> Browsers[Install Playwright browser]
    Browsers --> Lint[Run Ruff]
    Lint --> Tests[Run Pytest]
    Tests --> Report[Publish JUnit/HTML results]
    Tests --> Artifacts[Upload reports even after failure]
```

`APP_URL`, `API_URL`, `BROWSER`, `HEADLESS`, and timeout values are safe
configuration variables. User credentials must be injected as masked secrets.
`RUN_MUTATIONS` should remain `false` for pull requests unless a protected test
environment and cleanup strategy are available.

## Workflow triggers

- `push` to `main`: validates changes after merge.
- `pull_request` targeting `main`: protects the branch before merge.
- `workflow_dispatch`: allows an engineer to run the workflow manually.
- `schedule`: runs a nightly smoke check against the demo environment.

`concurrency` cancels stale runs for the same branch or pull request. This
prevents several superseded commits from consuming runners simultaneously.

## Job dependency graph

```mermaid
flowchart LR
    L[lint] --> A[api smoke tests]
    L --> U[Chromium UI smoke tests]
    A --> AR[API artifacts]
    U --> UR[UI artifacts]
```

The API and UI jobs run in parallel after lint succeeds. They use separate
runner processes, so their session-scoped fixtures do not share a browser.

## Quality gates

1. Dependency installation succeeds.
2. Ruff reports no blocking issues.
3. API smoke tests pass.
4. Chromium UI smoke tests pass.
5. Mutation and cross-browser suites run only in explicitly configured jobs.

The workflow sets `RUN_MUTATIONS=false`. This is deliberate: mutation tests
could change shared remote data and should run only against an isolated test
environment with credentials and cleanup.

## Reporting

The declared `pytest-html` dependency creates human-readable reports. Pytest's
`--junitxml` output gives CI tooling machine-readable test results. Both API and
UI reports are uploaded with `if: always()`, so a failing test still leaves
diagnostic evidence for investigation.

## Interview talking points

- `needs: lint` is a quality gate: test jobs do not consume runner time when the
  source fails static analysis.
- `actions/setup-python` plus pip caching reduces repeated dependency downloads.
- `permissions: contents: read` follows least privilege for a read-only test
  workflow.
- CI uses environment variables for URLs and execution flags. Secrets such as
  credentials should be added through repository/environment secrets and never
  written to logs.
- `--with-deps` installs the Linux libraries required by Chromium on an Ubuntu
  runner; installing only the browser binary can fail on a clean runner.

