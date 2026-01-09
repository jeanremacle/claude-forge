# Claude Forge

![CI Status](https://github.com/jeanremacle/claude-forge/workflows/CI/badge.svg)
![Python Version](https://img.shields.io/badge/python-3.10%20%7C%203.11%20%7C%203.12%20%7C%203.13-blue)
![Code Quality](https://img.shields.io/badge/pylint-10%2F10-brightgreen)
![Security](https://img.shields.io/badge/bandit-passing-brightgreen)

A scaffolding tool for Claude Code projects that creates well-structured project directories from seed prompts.

## Features

- **Project Scaffolding**: Creates complete project structure from a Markdown seed prompt
- **Claude Code Integration**: Automatically generates `.claude/` configuration with project-specific skills
- **Git Ready**: Initializes git repository with sensible `.gitignore` and initial commit
- **Dry Run Mode**: Preview changes before creating files
- **Flexible Configuration**: Customizable project names, git root, and commit messages

## Installation

```bash
# Clone the repository
git clone <repository-url>
cd claude-forge

# Create virtual environment with pyenv
pyenv virtualenv 3.13.2 claude-forge
pyenv local claude-forge

# Install dependencies
# For basic usage (core script needs no external deps):
pip install --upgrade pip

# For development with testing, linting, and tooling:
pip install -r requirements.txt

# For full development environment:
pip install -r requirements-dev.txt

# Make the script executable (optional)
chmod +x claude-forge.py
```

**Note**: The core `claude-forge.py` script uses **only Python standard library** and has zero external dependencies. The `requirements.txt` provides optional development tools for testing, linting, and packaging.

## Usage

### Basic Usage

```bash
python claude-forge.py /path/to/seed_prompt.md
```

### Advanced Options

```bash
# Custom project name
python claude-forge.py prompt.md --project-name "My Awesome Project"

# Dry run (preview without creating)
python claude-forge.py prompt.md --dry-run

# Skip git initialization
python claude-forge.py prompt.md --skip-git

# Custom git root directory
python claude-forge.py prompt.md --git-root ~/projects

# Custom commit message
python claude-forge.py prompt.md --commit-message "Bootstrap project"

# Verbose output
python claude-forge.py prompt.md --verbose

# Force overwrite existing directory
python claude-forge.py prompt.md --force
```

## What Gets Created

When you run Claude Forge, it creates:

```
~/git/<project-slug>/
├── .claude/
│   ├── settings.json          # Project permissions and config
│   └── skills/
│       └── project-scaffold/
│           └── SKILL.md       # Bootstrap skill for Claude Code
├── config/
│   └── SEED_PROMPT.md         # Copy of original prompt
├── .gitignore                 # Sensible defaults for Python/Claude projects
├── CLAUDE.md                  # Project memory for Claude Code
└── README.md                  # Project documentation
```

## Project Structure

- **`claude-forge.py`** - Main scaffolding script
- **`requirements.txt`** - Python dependencies
- **`README.md`** - This file
- **`LICENSE`** - MIT License
- **`.gitignore`** - Git ignore rules
- **`.python-version`** - Pyenv local version

## How It Works

1. **Read Seed Prompt**: Takes a Markdown file describing your project intent
2. **Extract Project Name**: Uses first H1 heading or filename as project name
3. **Generate Slug**: Creates filesystem-friendly directory name
4. **Create Structure**: Builds complete project directory with:
   - Claude Code configuration and skills
   - Git repository with initial commit
   - Documentation templates
5. **Bootstrap Ready**: Project is ready for Claude Code to continue building

## Seed Prompt Format

Your seed prompt should be a Markdown file describing your project:

```markdown
# My Project Name

This project aims to create a web application for tracking personal fitness goals.

## Goals
- User authentication
- Goal tracking
- Progress visualization
- Mobile-responsive design

## Tech Stack
- Backend: Python/FastAPI
- Frontend: React/TypeScript
- Database: PostgreSQL
```

## Next Steps After Scaffolding

1. Navigate to your new project:
   ```bash
   cd ~/git/<project-slug>
   ```

2. Start Claude Code:
   ```bash
   claude
   ```

3. Ask Claude to bootstrap:
   ```
   Load the `project-scaffold` skill and execute the bootstrap plan described in CLAUDE.md.
   ```

4. Claude will propose a folder structure based on your seed prompt and create it after approval.

## VSCode Setup

This project includes comprehensive VSCode configuration for Python development:

### Opening the Workspace

```bash
# Open the workspace file directly
code claude-forge.code-workspace
```

Or from within VSCode: `File > Open Workspace from File...` → select `claude-forge.code-workspace`

### Features Included

**Workspace Configuration:**
- [claude-forge.code-workspace](claude-forge.code-workspace) - Complete workspace settings

**VSCode Settings (`.vscode/`):**
- [settings.json](.vscode/settings.json) - Python linting, formatting, testing
- [extensions.json](.vscode/extensions.json) - Recommended extensions
- [launch.json](.vscode/launch.json) - Debug configurations
- [tasks.json](.vscode/tasks.json) - Build and test tasks

**What You Get:**
- ✅ **Linting**: Ruff (fast), Pylint (thorough), Bandit (security)
- ✅ **Formatting**: Black with 100-char line length
- ✅ **Type Checking**: MyPy with strict mode
- ✅ **Testing**: Pytest with coverage reporting
- ✅ **Debugging**: Pre-configured launch configs for the script
- ✅ **Tasks**: One-click commands for all quality checks
- ✅ **Git Integration**: GitLens, Git Graph

### Recommended Extensions

Open the workspace and VSCode will prompt you to install recommended extensions. Key ones:

```
ms-python.python              # Python language support
ms-python.vscode-pylance      # Fast IntelliSense
ms-python.black-formatter     # Black formatting
charliermarsh.ruff            # Ruff linting
eamodio.gitlens              # Enhanced Git
sonarsource.sonarlint-vscode # Code quality
usernamehw.errorlens         # Inline error display
```

### Using Tasks

Press `Cmd+Shift+P` (Mac) or `Ctrl+Shift+P` (Windows/Linux) and type "Tasks":

- **Run All Quality Checks** - Format, lint, type check, security scan
- **Run Tests** - Execute pytest with coverage
- **Full CI Check** - Complete validation pipeline
- **Claude Forge: Test Dry Run** - Test the script

Or use keyboard shortcuts:
- `Cmd+Shift+B` - Default build task (all quality checks)
- `Cmd+Shift+T` - Run tests

### Debug Configurations

Press `F5` or go to Run & Debug panel:

1. **Claude Forge: Help** - Show help text
2. **Claude Forge: Dry Run** - Test with a prompt file
3. **Claude Forge: Debug with Prompt** - Full debugging
4. **Python: Pytest All** - Debug tests

## Requirements

- Python 3.8+
- Git (optional, can skip with `--skip-git`)
- pyenv (recommended for virtual environment management)
- VSCode (optional, but highly recommended for development)

## CI/CD

This project uses GitHub Actions for continuous integration and deployment:

### Automated Workflows

- **CI Pipeline**: Runs on every push and PR
  - Quality checks (ruff, black, mypy, pylint, bandit)
  - Multi-version Python testing (3.10, 3.11, 3.12, 3.13)
  - Security audits and vulnerability scanning
  - Integration tests

- **PR Checks**: Additional validation for pull requests
  - Semantic PR title validation
  - PR size warnings
  - Automated code review

- **Release Workflow**: Automated releases on version tags
  - Creates GitHub releases with changelogs
  - Builds distribution packages

- **Dependabot**: Weekly automated dependency updates

See [.github/workflows/README.md](.github/workflows/README.md) for detailed documentation.

### Quality Standards

All code must pass:
- **Pylint**: 10/10 score required
- **Mypy**: No type errors
- **Bandit**: No security issues
- **Black**: Consistent formatting
- **Ruff**: All linting rules

## Branching Strategy

This project follows a **Git Flow** inspired model:

- **`main`**: Production-ready code, protected, releases tagged here
- **`develop`**: Active development branch, integration branch, protected
- **`feature/*`**: New features (branch from `develop`)
- **`bugfix/*`**: Bug fixes (branch from `develop`)
- **`hotfix/*`**: Critical fixes (branch from `main`)

**Workflow:**
```bash
# Create feature branch
git checkout develop
git checkout -b feature/my-feature

# Make changes, commit, and create PR to develop
git add .
git commit -m "feat: add my feature"
git push -u origin feature/my-feature
gh pr create --base develop
```

See [BRANCHING_STRATEGY.md](BRANCHING_STRATEGY.md) for complete documentation.

## Contributing

Contributions welcome! Please feel free to submit a Pull Request.

**For Contributors:**

1. Fork the repository
2. Create a feature branch from `develop`: `git checkout -b feature/my-feature develop`
3. Install dev dependencies: `pip install -r requirements-dev.txt`
4. Run quality checks locally before pushing:
   ```bash
   # Run all checks
   ruff check claude-forge.py
   black --check claude-forge.py
   mypy claude-forge.py
   pylint claude-forge.py
   bandit -r claude-forge.py
   ```
5. Use conventional commit messages: `feat:`, `fix:`, `docs:`, etc.
6. Keep PRs focused and under 500 lines when possible
7. Create PR to `develop` branch (not `main`)
8. Ensure all CI checks pass before requesting review

**Branching Rules:**
- All feature PRs → `develop`
- Only release PRs → `main`
- Hotfixes → `main` then merged back to `develop`

## GitHub MCP Integration

Configure Claude CLI to interact with GitHub directly using the Model Context Protocol (MCP).

### ⭐ Recommended: Official GitHub MCP (30 seconds!)

**Easiest setup - just one command:**

```bash
claude mcp add --transport http --scope user github https://api.githubcopilot.com/mcp/
```

Then restart Claude CLI and you're done! No npm packages, no tokens, just OAuth.

✅ Official GitHub support
✅ OAuth authentication
✅ No manual token management
✅ Auto-updates

### What You Can Do

Once configured, Claude can:
- Create and manage issues and PRs
- Search repositories and code
- Manage branches and files
- View CI/CD status
- And much more!

### Documentation

- **[Official Method](GITHUB_MCP_OFFICIAL.md)** - Recommended (30 seconds)
- [Quick Start Guide](QUICK_START_MCP.md) - All methods including npm
- [Detailed npm Guide](GITHUB_MCP_SETUP.md) - Advanced npm package setup

## License

MIT License - see [LICENSE](LICENSE) file for details.

## Author

Created for use with [Claude Code](https://claude.ai/claude-code) by Anthropic.
