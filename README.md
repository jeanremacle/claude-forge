# Claude Forge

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

## Requirements

- Python 3.8+
- Git (optional, can skip with `--skip-git`)
- pyenv (recommended for virtual environment management)

## Contributing

Contributions welcome! Please feel free to submit a Pull Request.

## License

MIT License - see [LICENSE](LICENSE) file for details.

## Author

Created for use with [Claude Code](https://claude.ai/claude-code) by Anthropic.
