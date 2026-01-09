# GitHub MCP Package Update

## Issue

The original `@modelcontextprotocol/server-github` package has been deprecated:

```
npm warn deprecated @modelcontextprotocol/server-github@2025.4.8:
Package no longer supported. Contact Support at https://www.npmjs.com/support for more info.
```

## Solution

Use the actively maintained `@iflow-mcp/server-github` package instead.

## What Changed

All documentation and scripts have been updated to use the new package:

### Package Name
- ❌ Old: `@modelcontextprotocol/server-github`
- ✅ New: `@iflow-mcp/server-github`

### Installation Command
```bash
# Old (deprecated)
npm install -g @modelcontextprotocol/server-github

# New (active)
npm install -g @iflow-mcp/server-github
```

### Configuration in ~/.claude/settings.local.json
```json
{
  "mcpServers": {
    "github": {
      "command": "npx",
      "args": ["-y", "@iflow-mcp/server-github"],
      "env": {
        "GITHUB_PERSONAL_ACCESS_TOKEN": "your_token_here"
      }
    }
  }
}
```

## Updated Files

✅ All files have been updated with the new package name:

1. **GITHUB_MCP_SETUP.md** - Complete setup guide
2. **QUICK_START_MCP.md** - Quick reference
3. **setup-github-mcp.sh** - Automated setup script
4. **README.md** - Main documentation

## How to Install

### Method 1: Run the Setup Script (Easiest)

```bash
./setup-github-mcp.sh
```

The script will automatically:
- Install `@iflow-mcp/server-github`
- Prompt for your GitHub token
- Configure `~/.claude/settings.local.json`
- Test the installation

### Method 2: Manual Installation

```bash
# 1. Install the package
npm install -g @iflow-mcp/server-github

# 2. Get GitHub token
# Go to: https://github.com/settings/tokens
# Generate token with scopes: repo, workflow

# 3. Configure Claude
# Edit ~/.claude/settings.local.json:
{
  "mcpServers": {
    "github": {
      "command": "npx",
      "args": ["-y", "@iflow-mcp/server-github"],
      "env": {
        "GITHUB_PERSONAL_ACCESS_TOKEN": "ghp_your_token_here"
      }
    }
  }
}

# 4. Restart Claude CLI
```

## Package Information

**Package:** @iflow-mcp/server-github
**Version:** 0.6.2
**License:** MIT
**Published:** 5 months ago
**Binary:** `mcp-server-github`

**Dependencies:**
- @modelcontextprotocol/sdk: 1.0.1
- node-fetch: ^3.3.2
- zod: ^3.22.4
- And more...

## Verify Installation

After installation, verify it works:

```bash
# Check if installed
npm list -g @iflow-mcp/server-github

# Test the server
GITHUB_PERSONAL_ACCESS_TOKEN="your_token" \
  npx -y @iflow-mcp/server-github --help
```

## Features (Unchanged)

The functionality remains the same. You can still use all GitHub operations:

- Create/manage repositories
- Create/manage issues and PRs
- Search code and repositories
- Manage branches and files
- View CI/CD status
- And everything else!

## Alternative: Using the Binary Directly

After installing, you can also use the binary command:

```json
{
  "mcpServers": {
    "github": {
      "command": "mcp-server-github",
      "env": {
        "GITHUB_PERSONAL_ACCESS_TOKEN": "your_token_here"
      }
    }
  }
}
```

This is slightly faster as it doesn't need to use npx.

## Troubleshooting

### If you already installed the old package:

```bash
# Uninstall old package
npm uninstall -g @modelcontextprotocol/server-github

# Install new package
npm install -g @iflow-mcp/server-github

# Update your settings.local.json with new package name
# Restart Claude CLI
```

### If the server doesn't work:

1. Check the package is installed:
   ```bash
   npm list -g @iflow-mcp/server-github
   ```

2. Verify settings.local.json syntax (must be valid JSON)

3. Check your GitHub token has the right scopes

4. Restart Claude CLI

## Migration Notes

**If you're already using the old package:**

1. The old package might still work temporarily
2. Update to the new package when convenient
3. No data loss - just a package name change
4. Configuration format is identical

**If you're setting up for the first time:**

- Use `@iflow-mcp/server-github` from the start
- Follow the updated documentation
- Run `./setup-github-mcp.sh` for easiest setup

## Summary

✅ **Updated package:** `@iflow-mcp/server-github`
✅ **All docs updated**
✅ **Setup script updated**
✅ **Same features**
✅ **Ready to use**

Just run `./setup-github-mcp.sh` and you're good to go!
