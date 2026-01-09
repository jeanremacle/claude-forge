# GitHub MCP Server Setup for Claude CLI

This guide explains how to configure Claude CLI globally with a GitHub MCP (Model Context Protocol) server to enable GitHub operations directly from Claude.

## Overview

The GitHub MCP server allows Claude to:
- Create, read, and manage GitHub repositories
- Create and manage issues and pull requests
- Search repositories, code, and users
- Manage branches, commits, and files
- Fork repositories and more

## Prerequisites

1. **Claude CLI installed** (you're already using it!)
2. **Node.js/npm** for installing the MCP server
3. **GitHub Personal Access Token** with appropriate permissions

## Step 1: Create GitHub Personal Access Token

1. Go to GitHub Settings: https://github.com/settings/tokens
2. Click "Generate new token" → "Generate new token (classic)"
3. Give it a descriptive name: `Claude MCP Server`
4. Set expiration (recommend 90 days or No expiration for dev)
5. Select scopes:
   ```
   ✓ repo (Full control of private repositories)
   ✓ workflow (Update GitHub Action workflows)
   ✓ admin:org (if you need org access)
   ✓ delete_repo (if you need to delete repos)
   ✓ user (Update ALL user data)
   ```
6. Click "Generate token"
7. **Copy the token immediately** (you won't see it again!)

## Step 2: Install GitHub MCP Server

⚠️ **Note:** The old `@modelcontextprotocol/server-github` package has been deprecated. Use the actively maintained `@iflow-mcp/server-github` instead.

```bash
# Install globally (recommended)
npm install -g @iflow-mcp/server-github

# Or install locally in your home directory
mkdir -p ~/.mcp/servers
cd ~/.mcp/servers
npm install @iflow-mcp/server-github
```

## Step 3: Configure Claude CLI Globally

Claude CLI uses the `~/.claude/` directory for global configuration. You need to create or update the MCP configuration file.

### Option A: Using settings.local.json (Recommended for Claude CLI)

Create or update `~/.claude/settings.local.json`:

```bash
# Backup existing settings (if any)
cp ~/.claude/settings.local.json ~/.claude/settings.local.json.backup 2>/dev/null || true

# Create/update the settings file
cat > ~/.claude/settings.local.json << 'EOF'
{
  "mcpServers": {
    "github": {
      "command": "npx",
      "args": [
        "-y",
        "@iflow-mcp/server-github"
      ],
      "env": {
        "GITHUB_PERSONAL_ACCESS_TOKEN": "YOUR_GITHUB_TOKEN_HERE"
      }
    }
  },
  "permissions": {
    "allow": [
      "Bash(git init:*)",
      "Bash(git add:*)",
      "Bash(git commit:*)",
      "Bash(git push:*)",
      "Bash(gh:*)"
    ]
  }
}
EOF
```

**Important:** Replace `YOUR_GITHUB_TOKEN_HERE` with your actual GitHub token!

### Option B: Using Environment Variables (More Secure)

If you prefer not to store the token in the config file:

1. Add to your shell profile (`~/.zshrc` or `~/.bashrc`):

```bash
export GITHUB_PERSONAL_ACCESS_TOKEN="your_github_token_here"
```

2. Update `~/.claude/settings.local.json`:

```json
{
  "mcpServers": {
    "github": {
      "command": "npx",
      "args": [
        "-y",
        "@modelcontextprotocol/server-github"
      ]
    }
  }
}
```

3. Reload your shell:

```bash
source ~/.zshrc  # or source ~/.bashrc
```

## Step 4: Verify Installation

1. Restart Claude CLI (exit and start a new session)
2. In Claude, try asking:

```
"Can you list my GitHub repositories?"
"Create a new issue in jeanremacle/claude-forge"
"Show me recent pull requests in my repositories"
```

Claude should now have access to GitHub operations through the MCP server!

## Alternative MCP Server Options

### Option 1: iFlow MCP GitHub Server (Recommended)

The actively maintained option:

```json
{
  "mcpServers": {
    "github": {
      "command": "npx",
      "args": ["-y", "@iflow-mcp/server-github"],
      "env": {
        "GITHUB_PERSONAL_ACCESS_TOKEN": "YOUR_GITHUB_TOKEN_HERE"
      }
    }
  }
}
```

### Option 2: Use the Binary Directly

After installing `@iflow-mcp/server-github`, you can also use the binary:

```json
{
  "mcpServers": {
    "github": {
      "command": "mcp-server-github",
      "env": {
        "GITHUB_PERSONAL_ACCESS_TOKEN": "YOUR_GITHUB_TOKEN_HERE"
      }
    }
  }
}
```

## Configuration File Locations

Claude CLI configuration can be in multiple locations (checked in order):

1. **Project-specific**: `./.claude/settings.json` (in your project)
2. **Global user settings**: `~/.claude/settings.local.json` (recommended)
3. **Global config**: `~/.claude/config.json` (for other settings)

## Available GitHub MCP Tools

Once configured, Claude can use these GitHub operations:

### Repository Operations
- `create_repository` - Create new repositories
- `get_repository` - Get repository details
- `update_repository` - Update repository settings
- `fork_repository` - Fork a repository
- `list_repositories` - List user's repositories

### Issue Operations
- `create_issue` - Create new issues
- `update_issue` - Update existing issues
- `list_issues` - List repository issues
- `add_issue_comment` - Comment on issues

### Pull Request Operations
- `create_pull_request` - Create PRs
- `list_pull_requests` - List PRs
- `get_pull_request` - Get PR details
- `merge_pull_request` - Merge PRs

### Branch Operations
- `create_branch` - Create new branches
- `list_branches` - List branches
- `get_branch` - Get branch details

### File Operations
- `get_file_contents` - Read file contents
- `create_or_update_file` - Create/update files
- `push_files` - Push multiple files

### Search Operations
- `search_repositories` - Search for repos
- `search_code` - Search code
- `search_issues` - Search issues
- `search_users` - Search users

## Example Usage in Claude

Once configured, you can ask Claude things like:

```
"Create a new GitHub issue in jeanremacle/claude-forge titled
'Add pytest tests' with label 'enhancement'"

"Show me all open PRs in my repositories"

"Create a new branch called 'feature/new-api' in jeanremacle/claude-forge"

"Search for Python repositories with over 1000 stars"

"Get the contents of README.md from jeanremacle/claude-forge"

"Create a new repository called 'my-new-project' with description
'My awesome project' and initialize with README"
```

## Troubleshooting

### MCP Server Not Found

If Claude can't find the MCP server:

```bash
# Verify npm package is installed
npm list -g @iflow-mcp/server-github

# Or check local installation
ls ~/.mcp/servers/node_modules/@iflow-mcp/

# Reinstall if needed
npm install -g @iflow-mcp/server-github
```

### Permission Denied

If you get permission errors:

1. Check your GitHub token has the required scopes
2. Verify the token is correctly set in the environment/config
3. Try regenerating the token with broader permissions

### Claude Can't See the MCP Server

1. Make sure you've restarted Claude CLI after configuration
2. Check the config file syntax (must be valid JSON)
3. Verify the file is at `~/.claude/settings.local.json`

### Test MCP Server Directly

```bash
# Test the server manually
GITHUB_PERSONAL_ACCESS_TOKEN="your_token" \
  npx -y @iflow-mcp/server-github

# It should start and show available tools
```

## Security Best Practices

1. **Use token expiration**: Set tokens to expire after 90 days
2. **Minimal scopes**: Only grant necessary permissions
3. **Rotate tokens**: Regularly regenerate tokens
4. **Secure storage**: Use environment variables instead of config files
5. **Gitignore**: Ensure `settings.local.json` is in `.gitignore`
6. **Never commit tokens**: Double-check before committing

## Integration with This Project

For the claude-forge project, you can now:

```
"Create a GitHub issue in jeanremacle/claude-forge to track the
new feature we discussed"

"Open a PR in jeanremacle/claude-forge with the changes we just made"

"Check if there are any open issues in jeanremacle/claude-forge
that need attention"

"Show me the CI workflow status for jeanremacle/claude-forge"
```

## Additional MCP Servers

You can add multiple MCP servers for different services:

```json
{
  "mcpServers": {
    "github": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-github"],
      "env": {
        "GITHUB_PERSONAL_ACCESS_TOKEN": "your_token"
      }
    },
    "filesystem": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-filesystem"],
      "args": ["/Users/jean/git"]
    },
    "sqlite": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-sqlite"],
      "args": ["/path/to/your/database.db"]
    }
  }
}
```

## Documentation Links

- **MCP Specification**: https://modelcontextprotocol.io/
- **GitHub MCP Server**: https://github.com/modelcontextprotocol/servers/tree/main/src/github
- **Claude MCP Documentation**: https://docs.anthropic.com/claude/docs/mcp
- **GitHub API**: https://docs.github.com/en/rest

## Summary

✅ **Configuration complete when:**
- GitHub token created with appropriate scopes
- MCP server installed via npm
- `~/.claude/settings.local.json` configured
- Claude CLI restarted
- Test commands work successfully

You can now use Claude to interact with GitHub directly without leaving the CLI!
