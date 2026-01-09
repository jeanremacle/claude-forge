#!/usr/bin/env python3
# pylint: disable=invalid-name
"""
Claude Forge – scaffold a new Claude Code project from a seed prompt.

Usage:
    python claude_forge.py /path/to/seed_prompt.md
    python claude_forge.py /path/to/seed_prompt.md --project-name "Cool Agent Lab"
    python claude_forge.py /path/to/seed_prompt.md --dry-run
    python claude_forge.py /path/to/seed_prompt.md --skip-git

Behavior:
  - Creates a new project directory under $HOME/git/<slug>
  - Copies/embeds the seed prompt into CLAUDE.md
  - Adds a project-specific bootstrap Skill in .claude/skills/project-scaffold
  - Creates minimal .claude/settings.json and .gitignore
  - Initializes a git repo and makes the first commit (unless --skip-git)
"""

import argparse
import json
import logging
import os
import re
import subprocess  # nosec B404 - subprocess is used safely for git commands only
import sys
from pathlib import Path
from textwrap import dedent

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s: %(message)s",
)
logger = logging.getLogger(__name__)


def slugify(name: str) -> str:
    """Convert a project name to a filesystem-friendly slug."""
    name = name.strip().lower()
    # Replace non-alphanumeric with hyphens
    name = re.sub(r"[^a-z0-9]+", "-", name)
    # Collapse multiple hyphens
    name = re.sub(r"-{2,}", "-", name)
    slug = name.strip("-")

    # Validation: ensure we have a valid slug
    if not slug or slug == "-":
        logger.error("Invalid project name resulted in empty slug: '%s'", name)
        return "claude-project"

    return slug


def read_file(path: Path) -> str:
    """Read a file and return its contents."""
    try:
        return path.read_text(encoding="utf-8")
    except FileNotFoundError:
        logger.error("File not found: %s", path)
        sys.exit(1)
    except PermissionError:
        logger.error("Permission denied reading: %s", path)
        sys.exit(1)
    except OSError as e:
        logger.error("Error reading %s: %s", path, e)
        sys.exit(1)


def detect_project_name(prompt_path: Path, prompt_content: str) -> str:
    """
    Heuristic:
      1. First H1 heading (# ...)
      2. Else stem of the file
    """
    for line in prompt_content.splitlines():
        line = line.strip()
        if line.startswith("# "):
            name = line[2:].strip()
            if name:  # Ensure it's not empty
                return name
    return prompt_path.stem


def ensure_dir(path: Path, dry_run: bool = False) -> None:
    """Create directory if it doesn't exist."""
    if dry_run:
        logger.info("[DRY RUN] Would create directory: %s", path)
        return
    path.mkdir(parents=True, exist_ok=True)


def run_git_init(
    project_root: Path, commit_message: str, dry_run: bool = False
) -> None:
    """Initialize a git repo and make the first commit."""
    if dry_run:
        logger.info("[DRY RUN] Would initialize git repository in: %s", project_root)
        logger.info("[DRY RUN] Would create commit: '%s'", commit_message)
        return

    try:
        # Check if git is available
        subprocess.run(  # nosec B603, B607 - git is a trusted command
            ["git", "--version"], capture_output=True, check=True, timeout=5
        )

        # Initialize repo
        subprocess.run(  # nosec B603, B607 - git is a trusted command
            ["git", "init"],
            cwd=project_root,
            capture_output=True,
            check=True,
            timeout=10,
        )
        logger.info("Initialized git repository")

        # Add all files
        subprocess.run(  # nosec B603, B607 - git is a trusted command
            ["git", "add", "."],
            cwd=project_root,
            capture_output=True,
            check=True,
            timeout=10,
        )

        # Create initial commit
        subprocess.run(  # nosec B603, B607 - git with user commit message
            ["git", "commit", "-m", commit_message],
            cwd=project_root,
            capture_output=True,
            check=True,
            timeout=10,
        )
        logger.info("Created initial commit: '%s'", commit_message)

    except FileNotFoundError:
        logger.warning("git not found on PATH. Skipping git initialization.")
    except subprocess.TimeoutExpired:
        logger.warning("git command timed out. Skipping git initialization.")
    except subprocess.CalledProcessError as e:
        logger.warning("git command failed: %s", e)
        if e.stderr:
            logger.debug("git stderr: %s", e.stderr.decode("utf-8", errors="ignore"))


def create_gitignore(project_root: Path, dry_run: bool = False) -> None:
    """Create .gitignore file."""
    gitignore = dedent(
        """
        # Claude / project local settings
        .claude/settings.local.json

        # Python
        __pycache__/
        *.py[cod]
        .venv/
        venv/

        # macOS
        .DS_Store

        # Misc
        *.log
        .idea/
        .vscode/
        """
    ).lstrip()

    path = project_root / ".gitignore"
    if dry_run:
        logger.info("[DRY RUN] Would create: %s", path)
        return

    path.write_text(gitignore, encoding="utf-8")
    logger.debug("Created: %s", path)


def create_settings_json(claude_dir: Path, dry_run: bool = False) -> None:
    """
    Minimal project-level settings.
    You can extend this later via /config inside Claude Code.
    """
    settings = {
        "permissions": {
            "deny": [
                "Read(./.env)",
                "Read(./.env.*)",
                "Read(./secrets/**)",
                "Read(./config/credentials.json)",
                "Read(./build)",
            ]
        },
        # Keep it simple; you can refine later
        "respectGitignore": True,
    }

    path = claude_dir / "settings.json"
    if dry_run:
        logger.info("[DRY RUN] Would create: %s", path)
        return

    path.write_text(json.dumps(settings, indent=2), encoding="utf-8")
    logger.debug("Created: %s", path)


def create_claude_md(
    project_root: Path, project_name: str, seed_prompt: str, dry_run: bool = False
) -> None:
    """
    Create CLAUDE.md using the seed prompt as core context,
    and append a clear bootstrap section instructing Claude
    how to use the project-scaffold skill.
    """
    claude_md = dedent(
        f"""
        # {project_name}

        > Project memory and operating instructions for Claude Code.

        <!--
        This file was generated by Claude Forge from an initial prompt.
        Keep it updated as the project evolves: architecture, stack, conventions, etc.
        -->

        ## Seed prompt

        The following content was imported from the original Markdown prompt
        that defines the initial intent and scope of this project.

        ---
        """
    ).lstrip()

    claude_md += "\n" + seed_prompt.strip() + "\n\n---\n"

    claude_md += dedent(
        """
        ## Claude Code bootstrap instructions

        When Claude Code attaches to this project for the first time:

        1. Load the `project-scaffold` Skill defined in `.claude/skills/project-scaffold/SKILL.md`.
        2. Read the **Seed prompt** section above and infer:
           - The purpose of this project
           - Likely technology stack(s)
           - Types of artefacts to be produced (code, docs, scripts, data, etc.)
        3. Propose a concrete initial folder structure, for example:
           - `src/` – main source code
           - `tests/` – automated tests
           - `docs/` – documentation and design notes
           - `scripts/` – helper scripts or CLIs
           - `.claude/` – project-specific Claude configuration (skills, agents, commands)
        4. After user approval, create the agreed folders and minimal placeholder files
           (README stubs, example config, etc.) using filesystem operations.
        5. Create additional **project-specific Skills** in `.claude/skills/` that:
           - Capture domain knowledge and style guides specific to this repository
           - Describe architecture constraints, patterns, and anti-patterns
           - Encapsulate repeatable workflows (e.g. refactor-flow, test-flow, release-notes)
        6. Keep global Skills enabled and avoid duplicating their responsibilities.
           Prefer small, project-focused Skills that extend the global ones.

        The long-term goal is that a new contributor can:
        - Open Claude Code in this project
        - Read `CLAUDE.md`
        - Browse `.claude/skills/`
        - And immediately understand how to collaborate with Claude on this codebase.
        """
    )

    path = project_root / "CLAUDE.md"
    if dry_run:
        logger.info("[DRY RUN] Would create: %s", path)
        return

    path.write_text(claude_md, encoding="utf-8")
    logger.debug("Created: %s", path)


def create_readme(
    project_root: Path, project_name: str, slug: str, dry_run: bool = False
) -> None:
    """Create README.md file."""
    readme = dedent(
        f"""
        # {project_name}

        Bootstrapped with **Claude Forge**.

        ## Structure

        - `CLAUDE.md` – main project memory and instructions for Claude Code
        - `.claude/` – project-specific configuration, skills, agents, commands
        - Project folders (`src/`, `tests/`, `docs/`, etc.) are expected to be created
          by Claude Code using the `project-scaffold` Skill.

        ## Getting started

        ```bash
        cd ~/git/{slug}
        claude
        ```

        In the Claude Code session:

        1. Ask: "Please load the `project-scaffold` skill and execute the bootstrap plan."
        2. Review the proposed folder structure and confirm.
        3. Let Claude create the folders, extra skills, and any initial files.
        """
    ).lstrip()

    path = project_root / "README.md"
    if dry_run:
        logger.info("[DRY RUN] Would create: %s", path)
        return

    path.write_text(readme, encoding="utf-8")
    logger.debug("Created: %s", path)


def create_project_scaffold_skill(
    skills_dir: Path, project_name: str, dry_run: bool = False
) -> None:
    """
    Create a project-specific Skill that tells Claude how to bootstrap the repo.
    This is intentionally generic so it can be reused for many projects.
    """
    project_scaffold_dir = skills_dir / "project-scaffold"
    ensure_dir(project_scaffold_dir, dry_run)

    skill_md = dedent(
        f"""
        ---
        name: project-scaffold
        description: Project-specific bootstrap skill to design structure and local Claude Code skills for this repository.
        ---

        # Project Scaffold Skill

        You are a project bootstrapper for **{project_name}**.

        ## Purpose

        When this Skill is active, your job is to:

        1. Analyze the repository state and `CLAUDE.md` to understand:
           - Project purpose and domain
           - Expected tech stack
           - Types of artefacts (apps, libraries, infra, docs, data workflows, etc.)
        2. Propose an initial folder structure that:
           - Separates application code, tests, docs, and automation
           - Leaves room for future expansion (e.g. `infra/`, `mcp/`, `packages/`)
        3. After human approval, create the agreed folders and minimal placeholder files.

        ## Operating procedure

        1. Inspect the repository:
           - Read `CLAUDE.md`
           - List current files/folders in the project root
        2. Draft a folder structure proposal, for example:
           - `src/` – main source code organized by modules or features
           - `tests/` – unit/integration tests
           - `docs/` – documentation (architecture, decisions, runbooks)
           - `scripts/` – helper CLIs, migration tools, maintenance scripts
           - `infra/` – infrastructure as code, deployment, CI/CD config (if relevant)
        3. Ask the user to confirm or adjust the proposal.
        4. Once confirmed, create:
           - The folders themselves
           - Small `README.md` files in each major folder describing its purpose
        5. Create additional **project Skills** in `.claude/skills/`, such as:
           - `architecture-guidelines` – how this project should be structured
           - `domain-knowledge` – glossary, domain concepts, and edge cases
           - `workflow-{{something}}` – reusable flows (e.g. refactor, bugfix, release prep)

        ## Constraints

        - Do **not** duplicate global skills or personal skills.
        - Keep each Skill focused and under ~500 lines; use extra reference files
          for deep detail when needed.
        - Prefer creating or updating documentation files under `docs/` instead of
          embedding long explanations directly into Skills.

        ## When to use this Skill

        - First time this repository is used with Claude Code.
        - When the overall structure needs a major reorganization.
        - When onboarding a new contributor who needs a clean structure.

        When in doubt, propose a plan, get confirmation, then execute it step by step.
        """
    ).lstrip()

    path = project_scaffold_dir / "SKILL.md"
    if dry_run:
        logger.info("[DRY RUN] Would create: %s", path)
        return

    path.write_text(skill_md, encoding="utf-8")
    logger.debug("Created: %s", path)


def validate_existing_directory(project_root: Path, force: bool) -> None:
    """Validate that target directory is safe to use."""
    if not project_root.exists():
        return

    if not any(project_root.iterdir()):
        # Empty directory is fine
        return

    # Check for existing .claude directory
    claude_dir = project_root / ".claude"
    if claude_dir.exists() and not force:
        logger.error(
            "Target directory already has .claude configuration: %s\n"
            "This might overwrite existing Claude Code settings.\n"
            "Use --force if you really want to proceed.",
            project_root,
        )
        sys.exit(1)

    if not force:
        logger.error(
            "Target directory already exists and is not empty: %s\n"
            "Use --force if you really want to reuse it.",
            project_root,
        )
        sys.exit(1)


def main() -> None:  # pylint: disable=too-many-statements
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description="Scaffold a Claude Code project from a seed prompt.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=dedent(
            """
            Examples:
              %(prog)s prompt.md
              %(prog)s prompt.md --project-name "My Project"
              %(prog)s prompt.md --dry-run
              %(prog)s prompt.md --skip-git
              %(prog)s prompt.md --verbose
        """
        ),
    )
    parser.add_argument(
        "prompt_path",
        type=str,
        help="Path to the Markdown file containing the initial project prompt.",
    )
    parser.add_argument(
        "--project-name",
        type=str,
        default=None,
        help=(
            "Optional explicit project name. "
            "Defaults to first H1 in the prompt, or the file name."
        ),
    )
    parser.add_argument(
        "--git-root",
        type=str,
        default=None,
        help="Root folder for git projects. Defaults to $HOME/git.",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Allow using an existing non-empty directory (use with care).",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Show what would be created without actually creating anything.",
    )
    parser.add_argument(
        "--skip-git",
        action="store_true",
        help="Skip git initialization.",
    )
    parser.add_argument(
        "--commit-message",
        type=str,
        default="Initial Claude Code scaffold",
        help=(
            "Custom commit message for initial commit. "
            "Default: 'Initial Claude Code scaffold'"
        ),
    )
    parser.add_argument(
        "--verbose",
        "-v",
        action="store_true",
        help="Enable verbose output (debug logging).",
    )

    args = parser.parse_args()

    # Configure logging level
    if args.verbose:
        logger.setLevel(logging.DEBUG)

    if args.dry_run:
        logger.info("=" * 60)
        logger.info("DRY RUN MODE - No files will be created")
        logger.info("=" * 60)

    # Validate and read prompt
    prompt_path = Path(args.prompt_path).expanduser().resolve()
    if not prompt_path.is_file():
        logger.error("Seed prompt not found: %s", prompt_path)
        sys.exit(1)

    seed_prompt = read_file(prompt_path)
    project_name = args.project_name or detect_project_name(prompt_path, seed_prompt)
    slug = slugify(project_name)

    logger.info("Project name: %s", project_name)
    logger.info("Project slug: %s", slug)

    # Determine project root
    home = Path(os.environ.get("HOME", str(Path.home())))
    git_root = Path(args.git_root).expanduser() if args.git_root else home / "git"
    ensure_dir(git_root, args.dry_run)

    project_root = git_root / slug
    logger.info("Target directory: %s", project_root)

    # Validate existing directory
    if not args.dry_run:
        validate_existing_directory(project_root, args.force)
        ensure_dir(project_root, args.dry_run)

    # Create supporting files/directories
    logger.info("Creating project structure...")
    create_gitignore(project_root, args.dry_run)
    create_readme(project_root, project_name, slug, args.dry_run)
    create_claude_md(project_root, project_name, seed_prompt, args.dry_run)

    claude_dir = project_root / ".claude"
    skills_dir = claude_dir / "skills"
    ensure_dir(skills_dir, args.dry_run)

    create_settings_json(claude_dir, args.dry_run)
    create_project_scaffold_skill(skills_dir, project_name, args.dry_run)

    # Optionally keep a copy of the original prompt
    config_dir = project_root / "config"
    ensure_dir(config_dir, args.dry_run)

    seed_path = config_dir / "SEED_PROMPT.md"
    if args.dry_run:
        logger.info("[DRY RUN] Would create: %s", seed_path)
    else:
        seed_path.write_text(seed_prompt, encoding="utf-8")
        logger.debug("Created: %s", seed_path)

    # Initialize git
    if not args.skip_git:
        run_git_init(project_root, args.commit_message, args.dry_run)
    else:
        logger.info("Skipping git initialization (--skip-git)")

    # Final output
    print()
    print("=" * 60)
    if args.dry_run:
        print(f"[DRY RUN] Would create project '{project_name}' at: {project_root}")
    else:
        print(f"✔ Project '{project_name}' scaffolded at: {project_root}")
    print("=" * 60)
    print()
    print("Next steps:")
    print(f"  cd {project_root}")
    print("  claude")
    print()
    print("In Claude Code, say something like:")
    print(
        '  "Load the `project-scaffold` skill and execute the bootstrap plan '
        'described in CLAUDE.md."'
    )


if __name__ == "__main__":
    main()
