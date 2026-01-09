# Branching Strategy

This repository follows a **Git Flow** inspired branching model with `main` and `develop` branches.

## Branch Overview

### Main Branches

#### `main`
- **Purpose**: Production-ready code
- **Protection**: Protected branch with required status checks
- **Merges from**: `develop` (via pull request)
- **Releases**: All releases are tagged from `main`
- **CI/CD**: Full CI pipeline + deployment workflows

#### `develop`
- **Purpose**: Integration branch for features
- **Protection**: Protected branch with required status checks
- **Merges from**: Feature branches, bugfix branches
- **Merges to**: `main` (via pull request for releases)
- **CI/CD**: Full CI pipeline

### Supporting Branches

#### Feature Branches (`feature/*`)
- **Purpose**: New features and enhancements
- **Naming**: `feature/description` or `feature/issue-number-description`
- **Branch from**: `develop`
- **Merge to**: `develop`
- **Examples**:
  - `feature/add-tests`
  - `feature/23-improve-logging`
  - `feature/github-integration`

#### Bugfix Branches (`bugfix/*`)
- **Purpose**: Non-critical bug fixes
- **Naming**: `bugfix/description` or `bugfix/issue-number-description`
- **Branch from**: `develop`
- **Merge to**: `develop`
- **Examples**:
  - `bugfix/fix-validation`
  - `bugfix/45-handle-empty-input`

#### Hotfix Branches (`hotfix/*`)
- **Purpose**: Critical production fixes
- **Naming**: `hotfix/description` or `hotfix/issue-number-description`
- **Branch from**: `main`
- **Merge to**: Both `main` AND `develop`
- **Examples**:
  - `hotfix/security-vulnerability`
  - `hotfix/critical-crash`

## Workflow

### For New Features

```bash
# 1. Ensure you're on develop and up to date
git checkout develop
git pull origin develop

# 2. Create feature branch
git checkout -b feature/my-new-feature

# 3. Make changes and commit
git add .
git commit -m "feat: add my new feature"

# 4. Push to remote
git push -u origin feature/my-new-feature

# 5. Create pull request to develop
gh pr create --base develop --title "feat: add my new feature"

# 6. After approval and CI passes, merge to develop
# 7. Delete feature branch
git branch -d feature/my-new-feature
git push origin --delete feature/my-new-feature
```

### For Bug Fixes

```bash
# 1. Create bugfix branch from develop
git checkout develop
git pull origin develop
git checkout -b bugfix/fix-issue

# 2. Fix the bug and commit
git add .
git commit -m "fix: resolve issue with validation"

# 3. Push and create PR to develop
git push -u origin bugfix/fix-issue
gh pr create --base develop --title "fix: resolve validation issue"
```

### For Hotfixes (Critical Production Bugs)

```bash
# 1. Create hotfix branch from main
git checkout main
git pull origin main
git checkout -b hotfix/critical-fix

# 2. Fix the issue and commit
git add .
git commit -m "fix: critical security vulnerability"

# 3. Create PR to main
git push -u origin hotfix/critical-fix
gh pr create --base main --title "hotfix: critical security vulnerability"

# 4. After merging to main, also merge to develop
git checkout develop
git pull origin develop
git merge main
git push origin develop
```

### For Releases

```bash
# 1. Create release PR from develop to main
git checkout develop
git pull origin develop
gh pr create --base main --title "chore: release v1.0.0"

# 2. After approval and merge, tag the release
git checkout main
git pull origin main
git tag v1.0.0
git push origin v1.0.0

# 3. GitHub Actions will automatically create the release
```

## CI/CD Behavior

### On Push to `develop`
- ✅ Run all quality checks
- ✅ Run tests on all Python versions
- ✅ Run security scans
- ✅ Run integration tests
- ❌ No deployment

### On Push to `main`
- ✅ Run all quality checks
- ✅ Run tests on all Python versions
- ✅ Run security scans
- ✅ Run integration tests
- ✅ Can trigger deployments (if configured)

### On Pull Request (to `main` or `develop`)
- ✅ Run all quality checks
- ✅ PR title validation
- ✅ PR size check
- ✅ Automated code review
- ✅ Required status checks must pass before merge

### On Release Tag (`v*.*.*`)
- ✅ Create GitHub release
- ✅ Generate changelog
- ✅ Build distribution packages
- ✅ Upload artifacts

## Branch Protection Rules

### For `main` branch

**Required Settings:**
- ✅ Require pull request before merging
- ✅ Require status checks to pass:
  - `quality-checks`
  - `security-audit`
  - `integration-test`
- ✅ Require branches to be up to date before merging
- ✅ Require conversation resolution before merging
- ✅ Do not allow bypassing the above settings
- ✅ Restrict pushes (only via PR)

**Optional Settings:**
- ✅ Require approvals: 1 (for team projects)
- ✅ Dismiss stale reviews
- ✅ Require review from Code Owners

### For `develop` branch

**Required Settings:**
- ✅ Require pull request before merging
- ✅ Require status checks to pass:
  - `quality-checks`
  - `integration-test`
- ✅ Require conversation resolution before merging

**Optional Settings:**
- ⚠️ Require approvals: Optional (can be skipped for solo projects)
- ✅ Allow force pushes: For maintainers only

## Commit Message Convention

Follow [Conventional Commits](https://www.conventionalcommits.org/):

### Format
```
<type>[optional scope]: <description>

[optional body]

[optional footer(s)]
```

### Types
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `style`: Code style changes (formatting, etc.)
- `refactor`: Code refactoring
- `perf`: Performance improvements
- `test`: Adding or updating tests
- `build`: Build system changes
- `ci`: CI/CD changes
- `chore`: Other changes (dependencies, etc.)

### Examples
```bash
feat: add GitHub MCP integration
fix: resolve validation error on empty input
docs: update README with branching strategy
ci: add develop branch to CI workflows
chore: update dependencies
```

### Breaking Changes
```bash
feat!: change API signature

BREAKING CHANGE: The API signature has changed from foo() to foo(bar)
```

## Setting Up Branch Protection

### Via GitHub CLI

```bash
# Protect main branch
gh api repos/jeanremacle/claude-forge/branches/main/protection \
  --method PUT \
  --field required_status_checks='{"strict":true,"contexts":["quality-checks","security-audit","integration-test"]}' \
  --field enforce_admins=true \
  --field required_pull_request_reviews='{"required_approving_review_count":1}' \
  --field restrictions=null

# Protect develop branch
gh api repos/jeanremacle/claude-forge/branches/develop/protection \
  --method PUT \
  --field required_status_checks='{"strict":true,"contexts":["quality-checks","integration-test"]}' \
  --field enforce_admins=false \
  --field required_pull_request_reviews=null \
  --field restrictions=null
```

### Via GitHub Web UI

1. Go to: https://github.com/jeanremacle/claude-forge/settings/branches
2. Click "Add branch protection rule"
3. For `main`:
   - Branch name pattern: `main`
   - ✅ Require a pull request before merging
   - ✅ Require status checks to pass before merging
   - Select: `quality-checks`, `security-audit`, `integration-test`
   - ✅ Require branches to be up to date before merging
4. For `develop`:
   - Branch name pattern: `develop`
   - ✅ Require a pull request before merging
   - ✅ Require status checks to pass before merging
   - Select: `quality-checks`, `integration-test`

## Quick Reference

| Action | Command |
|--------|---------|
| Create feature | `git checkout -b feature/name develop` |
| Create bugfix | `git checkout -b bugfix/name develop` |
| Create hotfix | `git checkout -b hotfix/name main` |
| PR to develop | `gh pr create --base develop` |
| PR to main | `gh pr create --base main` |
| Tag release | `git tag v1.0.0 && git push origin v1.0.0` |
| Switch to develop | `git checkout develop` |
| Switch to main | `git checkout main` |
| Update branch | `git pull origin <branch>` |

## Best Practices

1. **Always branch from the correct base**
   - Features/bugfixes → from `develop`
   - Hotfixes → from `main`

2. **Keep branches short-lived**
   - Merge features within a few days
   - Don't let branches diverge too much

3. **Pull before you push**
   - Always `git pull` before pushing
   - Resolve conflicts locally

4. **Use descriptive branch names**
   - Good: `feature/add-github-integration`
   - Bad: `fix`, `temp`, `test`

5. **Delete merged branches**
   - Clean up after PRs are merged
   - Keeps repository tidy

6. **Write good commit messages**
   - Follow conventional commits
   - Be descriptive but concise

7. **Keep commits atomic**
   - One logical change per commit
   - Makes history easier to understand

8. **Test before creating PR**
   - Run quality checks locally
   - Ensure all tests pass

9. **Review your own PR first**
   - Check the diff on GitHub
   - Ensure no unwanted changes

10. **Respond to PR feedback**
    - Address all comments
    - Mark conversations as resolved

## Troubleshooting

### Accidentally committed to wrong branch

```bash
# Save changes
git log -1  # Note the commit hash

# Go to correct branch
git checkout correct-branch

# Cherry-pick the commit
git cherry-pick <commit-hash>

# Go back and remove from wrong branch
git checkout wrong-branch
git reset --hard HEAD~1
```

### Need to sync develop with main after hotfix

```bash
git checkout develop
git pull origin develop
git merge main
git push origin develop
```

### Resolve merge conflicts

```bash
# Pull latest changes
git pull origin develop

# If conflicts, resolve them
# Edit conflicted files
git add <resolved-files>
git commit

# Push resolved changes
git push origin <your-branch>
```

## Summary

- **`main`**: Production-ready code, protected, releases tagged here
- **`develop`**: Active development, integration branch, protected
- **`feature/*`**: New features, branch from develop
- **`bugfix/*`**: Bug fixes, branch from develop
- **`hotfix/*`**: Critical fixes, branch from main, merge to both
- **All changes via PR**: No direct pushes to main or develop
- **CI runs on all branches**: Ensures quality at every step
- **Conventional commits**: Makes history clean and automated changelogs possible

**Current branch**: `develop` (active development branch)
**Default branch**: `main` (production)
