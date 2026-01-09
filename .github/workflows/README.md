# GitHub Actions CI/CD Workflows

This directory contains the GitHub Actions workflows for continuous integration and deployment.

## Workflows

### 1. **CI Workflow** ([ci.yml](ci.yml))

**Triggers:** Push to `main` or `develop`, Pull Requests to `main` or `develop`, Manual dispatch

The main continuous integration workflow that runs comprehensive quality checks on both main and develop branches:

#### Jobs:

- **quality-checks**: Runs on Python 3.10, 3.11, 3.12, and 3.13
  - Ruff linting
  - Black formatting check
  - Mypy type checking
  - Pylint static analysis (must achieve 10/10)
  - Bandit security scanning
  - Script execution test
  - Dry-run integration test

- **security-audit**: Security-focused checks
  - pip-audit for dependency vulnerabilities
  - Comprehensive Bandit security scan
  - Generates and uploads security reports

- **code-coverage**: Code quality reporting
  - Generates Pylint reports in JSON format
  - Uploads reports as artifacts (30-day retention)

- **integration-test**: Full end-to-end testing
  - Creates a real project using the script
  - Verifies all files and directories are created correctly
  - Tests git integration

- **build-status**: Final status check
  - Aggregates results from all jobs
  - Fails if any job fails

### 2. **PR Checks Workflow** ([pr-checks.yml](pr-checks.yml))

**Triggers:** Pull Request events to `main` or `develop` (opened, synchronized, reopened, ready_for_review)

Additional checks specific to pull requests:

**Note:** This project follows a Git Flow branching strategy. Features should be developed on `feature/*` branches and merged into `develop`. See [BRANCHING_STRATEGY.md](../../BRANCHING_STRATEGY.md) for details.

- **pr-title-check**: Validates PR titles follow conventional commit format
  - Supported types: feat, fix, docs, style, refactor, perf, test, build, ci, chore

- **pr-size-check**: Warns if PR is large (>500 lines changed)

- **code-review**: Automated code review checks
  - Detects debugging artifacts (print statements)
  - Identifies TODO/FIXME comments
  - Runs quality checks on changed files only

### 3. **Release Workflow** ([release.yml](release.yml))

**Triggers:** Push to version tags (v*.*.*), Manual dispatch

Handles versioned releases:

- **validate-release**: Runs all quality checks before release
- **create-release**: Creates GitHub release with changelog
- **build-distribution**: Builds distribution package

### 4. **Dependabot** ([../dependabot.yml](../dependabot.yml))

Automated dependency updates:

- **GitHub Actions**: Weekly updates for workflow actions
- **Python packages**: Weekly updates for pip dependencies
  - Groups dev dependencies together
  - Ignores major version updates by default

## Status Badges

Add these badges to your README.md:

```markdown
![CI Status](https://github.com/YOUR_USERNAME/claude-forge/workflows/CI/badge.svg)
![PR Checks](https://github.com/YOUR_USERNAME/claude-forge/workflows/PR%20Checks/badge.svg)
```

## Local Testing

Before pushing, ensure all checks pass locally:

```bash
# Run all quality checks
ruff check claude-forge.py
black --check claude-forge.py
mypy claude-forge.py
pylint claude-forge.py
bandit -r claude-forge.py

# Test the script
python claude-forge.py --help

# Run dry-run test
echo "# Test Project" > /tmp/test.md
python claude-forge.py /tmp/test.md --dry-run
```

## Secrets Required

Currently, no secrets are required. All workflows use the default `GITHUB_TOKEN`.

If you want to publish to PyPI in the future, you'll need:
- `PYPI_API_TOKEN`: PyPI API token for publishing packages

## Workflow Artifacts

The following artifacts are generated and stored:

1. **bandit-security-report** (30 days)
   - JSON report from Bandit security scans
   - Location: `bandit-report.json`

2. **pylint-report** (30 days)
   - JSON report from Pylint analysis
   - Location: `pylint-report.json`

3. **distribution-package** (90 days)
   - Release distribution files
   - Created during release workflow

## Troubleshooting

### Failed Checks

If a workflow fails:

1. Click on the failed job to see detailed logs
2. Look for the specific step that failed
3. Review the error messages in the collapsible groups
4. Fix the issue locally and test before pushing

### Skipping CI

To skip CI on a commit (use sparingly):

```bash
git commit -m "docs: update readme [skip ci]"
```

### Re-running Workflows

You can manually re-run any workflow from the Actions tab in GitHub.

## Best Practices

1. **Always run quality checks locally** before pushing
2. **Keep PRs small and focused** (<500 lines when possible)
3. **Use conventional commit messages** for automatic changelog generation
4. **Review security reports** regularly from the artifacts
5. **Update dependencies** via Dependabot PRs promptly
