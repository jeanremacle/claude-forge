# VSCode Setup Guide for Claude Forge

This document provides a quick reference for the VSCode development environment.

## Quick Start

```bash
cd /Users/jean/git/pythonlib/claude-forge
code claude-forge.code-workspace
```

## What's Configured

### 1. Workspace File: `claude-forge.code-workspace`
Complete workspace configuration with all settings, extensions, launch configs, and tasks integrated.

### 2. Settings (`.vscode/settings.json`)

**Python Environment:**
- Auto-activates pyenv virtual environment
- Uses Python 3.13.2 from `.python-version`

**Code Quality:**
- **Ruff**: Fast, modern Python linter (primary)
- **Pylint**: Traditional thorough linting (secondary)
- **Bandit**: Security vulnerability scanning
- **MyPy**: Strict type checking

**Formatting:**
- **Black**: Auto-format on save
- Line length: 100 characters
- Auto-organize imports

**Testing:**
- **Pytest**: With coverage reporting
- Auto-discover tests on save
- HTML coverage reports in `htmlcov/`

### 3. Extensions (`.vscode/extensions.json`)

**Required (will be prompted to install):**
- `ms-python.python` - Python language support
- `ms-python.vscode-pylance` - Fast IntelliSense
- `ms-python.black-formatter` - Black formatting
- `charliermarsh.ruff` - Ruff linting

**Recommended:**
- `eamodio.gitlens` - Enhanced Git features
- `mhutchie.git-graph` - Visual git graph
- `sonarsource.sonarlint-vscode` - Additional code quality
- `usernamehw.errorlens` - Inline error display
- `streetsidesoftware.code-spell-checker` - Spell checking
- `aaron-bond.better-comments` - Highlighted comments
- `gruntfuggly.todo-tree` - TODO management

### 4. Launch Configurations (`.vscode/launch.json`)

Press `F5` or use Run & Debug panel:

| Configuration | Purpose |
|--------------|---------|
| **Python: Current File** | Run/debug currently open Python file |
| **Claude Forge: Help** | Show help for the script |
| **Claude Forge: Dry Run** | Test with prompt file (no changes) |
| **Claude Forge: Debug with Prompt** | Full debugging with breakpoints |
| **Python: Pytest All** | Debug all tests |
| **Python: Pytest Current File** | Debug tests in current file |

### 5. Tasks (`.vscode/tasks.json`)

Access via `Cmd+Shift+P` → "Tasks: Run Task" or keyboard shortcuts:

**Primary Tasks:**
- `Cmd+Shift+B` - **Run All Quality Checks** (default build)
  - Formats code with Black
  - Lints with Ruff
  - Type checks with MyPy
  - Security scans with Bandit

**Testing:**
- **Run Tests** - Execute pytest with coverage
- **Run Tests with Coverage** - Detailed coverage report
- **Open Coverage Report** - Open HTML coverage in browser

**Individual Quality Tasks:**
- Format with Black
- Lint with Ruff
- Type Check with MyPy
- Security Check with Bandit

**Project Management:**
- Install Requirements
- Install Dev Requirements
- Clean Build Artifacts
- Show Python Info

**Claude Forge Specific:**
- Claude Forge: Help
- Claude Forge: Test Dry Run

### 6. Editor Config (`.editorconfig`)
Ensures consistent formatting across different editors:
- UTF-8 encoding
- LF line endings
- Trim trailing whitespace
- Insert final newline
- Python: 4 spaces, 100 char lines

## Keyboard Shortcuts

| Shortcut | Action |
|----------|--------|
| `F5` | Start debugging (current launch config) |
| `Cmd+Shift+B` | Run build task (all quality checks) |
| `Cmd+Shift+P` | Command palette |
| `Cmd+Shift+T` | Reopen closed tab |
| `Ctrl+` \` | Toggle terminal |
| `Cmd+P` | Quick file open |
| `Cmd+Shift+F` | Search in files |
| `Cmd+.` | Quick fix |
| `F12` | Go to definition |
| `Shift+F12` | Find all references |

## Recommended Workflow

### 1. First Time Setup
```bash
# Open workspace
code claude-forge.code-workspace

# Install recommended extensions when prompted
# VSCode will show a notification

# Install dependencies
pip install -r requirements-dev.txt
```

### 2. Daily Development
1. Open workspace: `code claude-forge.code-workspace`
2. Write code (auto-format on save enabled)
3. Run quality checks: `Cmd+Shift+B`
4. Run tests: "Run Tests" task
5. Debug if needed: `F5` with appropriate config

### 3. Before Committing
Run the **"Full CI Check"** task:
- Formats code
- Runs all linters
- Type checks
- Security scans
- Runs tests with coverage

Or manually:
```bash
black . --line-length=100
ruff check . --fix
mypy . --strict
bandit -r . -ll
pytest -v --cov --cov-report=html
```

## Troubleshooting

### Extensions Not Working
1. Check Python interpreter: `Cmd+Shift+P` → "Python: Select Interpreter"
2. Should show: `claude-forge (pyenv)`
3. Reload window: `Cmd+Shift+P` → "Developer: Reload Window"

### Linter Not Running
1. Open Output panel: `View > Output`
2. Select "Python" or "Ruff" from dropdown
3. Check for error messages
4. Ensure tools are installed: `pip install -r requirements-dev.txt`

### Virtual Environment Not Activating
1. Check `.python-version` exists: `cat .python-version`
2. Should show: `claude-forge`
3. Verify pyenv: `pyenv versions`
4. Manually activate in terminal: `pyenv local claude-forge`

### Tasks Not Appearing
1. `Cmd+Shift+P` → "Tasks: Run Task"
2. Should see all configured tasks
3. If not, reload window
4. Check `.vscode/tasks.json` exists

## Customization

### Personal Settings
Create `.vscode/settings.local.json` for personal settings (this file is gitignored):
```json
{
  "editor.fontSize": 14,
  "terminal.integrated.fontSize": 12,
  "workbench.colorTheme": "Dark+ (default dark)"
}
```

### Disable Specific Linter
In `.vscode/settings.json`:
```json
{
  "python.linting.pylintEnabled": false
}
```

### Change Line Length
Update in multiple places:
- `.vscode/settings.json`: `"python.formatting.blackArgs": ["--line-length=120"]`
- `.vscode/tasks.json`: Update Black task args
- `.editorconfig`: `max_line_length = 120`

## Resources

- [VSCode Python Tutorial](https://code.visualstudio.com/docs/python/python-tutorial)
- [Black Documentation](https://black.readthedocs.io/)
- [Ruff Documentation](https://docs.astral.sh/ruff/)
- [MyPy Documentation](https://mypy.readthedocs.io/)
- [Pytest Documentation](https://docs.pytest.org/)
