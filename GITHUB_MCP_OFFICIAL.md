# GitHub Official MCP Server Setup (Recommended)

⭐ **This is the easiest and officially recommended method!**

GitHub provides an official MCP server through the Claude CLI that's much simpler than npm packages.

## Quick Setup (30 seconds!)

### Step 1: Add GitHub MCP Server

```bash
# Add GitHub MCP server for all your projects
claude mcp add \
  --transport http \
  --scope user \
  github \
  https://api.githubcopilot.com/mcp/
```

That's it! The server is now configured globally for all your Claude projects.

### Step 2: Authenticate

When you first use GitHub features in Claude, you'll be prompted to authenticate with GitHub. Follow the prompts to authorize Claude.

### Step 3: Test It

Start Claude CLI and try:
```
"List my GitHub repositories"
"Show me recent issues in jeanremacle/claude-forge"
"Create a new branch in jeanremacle/claude-forge"
```

## Why Use the Official GitHub MCP Server?

✅ **Easier Setup** - No npm packages, no token management
✅ **Official Support** - Maintained by GitHub
✅ **Better Security** - OAuth flow instead of personal access tokens
✅ **Auto-Updates** - No manual package updates needed
✅ **Native Integration** - Built into Claude CLI

## Available Commands

### Add MCP Server
```bash
# User scope (all projects)
claude mcp add \
  --transport http \
  --scope user \
  github \
  https://api.githubcopilot.com/mcp/

# Project scope (current project only)
claude mcp add \
  --transport http \
  --scope project \
  github \
  https://api.githubcopilot.com/mcp/
```

### List MCP Servers
```bash
# List all configured MCP servers
claude mcp list
```

### Remove MCP Server
```bash
# Remove GitHub MCP server
claude mcp remove github
```

### Get Help
```bash
# Show MCP command help
claude mcp --help
claude mcp add --help
```

## Scope Options

### User Scope (Recommended)
```bash
claude mcp add --scope user github https://api.githubcopilot.com/mcp/
```
- Available in **all** your Claude projects
- Configured globally in `~/.claude/`
- Use this for your personal development

### Project Scope
```bash
claude mcp add --scope project github https://api.githubcopilot.com/mcp/
```
- Available only in the **current** project
- Configured in `./.claude/`
- Use this for project-specific setups

## What You Can Do

Once configured, Claude can:

### Repository Operations
- List your repositories
- Create new repositories
- Fork repositories
- Search repositories
- Get repository details

### Issue Management
- Create issues
- List and search issues
- Update issues
- Add comments
- Manage labels

### Pull Request Operations
- Create pull requests
- List and search PRs
- Review PRs
- Merge PRs
- Add comments

### Branch Operations
- Create branches
- List branches
- Get branch details
- Delete branches

### File Operations
- Read file contents
- Create/update files
- Get file history
- Search code

### CI/CD
- View workflow runs
- Get workflow status
- Trigger workflows

## Example Usage in Claude

```
"Create a new issue in jeanremacle/claude-forge with title 'Add tests'
and label it as 'enhancement'"

"Show me all open pull requests in my repositories"

"What's the CI status for the latest commit in jeanremacle/claude-forge?"

"Create a new branch called 'feature/mcp-docs' in jeanremacle/claude-forge"

"Search for Python repositories with 'machine learning' in the description"

"Show me the contents of README.md in jeanremacle/claude-forge"

"List all issues labeled 'bug' in jeanremacle/claude-forge"

"What workflows ran in the last 24 hours for jeanremacle/claude-forge?"
```

## Configuration Location

The GitHub MCP server configuration can be stored in multiple locations:

- **Primary config**: `~/.claude.json` (main configuration file)
- **User scope**: `~/.claude/settings.local.json` (legacy/alternative)
- **Project scope**: `./.claude/settings.json` (project-specific)

You can verify the configuration with:
```bash
# Check primary config
cat ~/.claude.json | python -m json.tool | grep -A5 mcpServers

# Or check legacy location
cat ~/.claude/settings.local.json | python -m json.tool
```

The configuration in `~/.claude.json` should look like:
```json
{
  "mcpServers": {
    "github": {
      "type": "http",
      "url": "https://api.githubcopilot.com/mcp/"
    }
  }
}
```

## Authentication

The official GitHub MCP server uses OAuth, so you don't need to:
- ❌ Create personal access tokens
- ❌ Manage token expiration
- ❌ Store tokens in config files
- ❌ Worry about token scopes

Instead:
- ✅ Authenticate once through the browser
- ✅ Tokens are managed automatically
- ✅ More secure OAuth flow
- ✅ Better permission management

## Troubleshooting

### MCP Server Not Working

If the GitHub MCP server isn't responding:

1. **List configured servers:**
   ```bash
   claude mcp list
   ```

2. **Check if GitHub is configured:**
   ```bash
   cat ~/.claude/settings.local.json | grep github
   ```

3. **Re-add the server:**
   ```bash
   claude mcp remove github
   claude mcp add --scope user github https://api.githubcopilot.com/mcp/
   ```

4. **Restart Claude CLI**

### Authentication Issues

If you're having authentication problems:

1. Claude will prompt you to authenticate when needed
2. Follow the browser OAuth flow
3. Make sure you authorize the requested permissions
4. Restart Claude CLI after authentication

### Server URL Issues

Make sure you're using the correct URL:
```
https://api.githubcopilot.com/mcp/
```

Note the trailing slash!

## Comparison: Official vs npm Package

| Feature | Official GitHub MCP | npm Package (@iflow-mcp) |
|---------|---------------------|--------------------------|
| **Setup** | One command | Install + configure + token |
| **Auth** | OAuth (automatic) | Manual PAT creation |
| **Security** | Better (OAuth) | Good (PAT) |
| **Updates** | Automatic | Manual `npm update` |
| **Maintenance** | GitHub official | Third-party |
| **Token Expiry** | Managed automatically | Manual renewal |
| **Scope Management** | Via OAuth | Via PAT scopes |
| **Recommended** | ✅ Yes | For advanced use cases |

## Migration from npm Package

If you previously installed the npm package:

### 1. Remove npm-based configuration

Edit `~/.claude/settings.local.json` and remove the old configuration:
```json
// Remove this:
{
  "mcpServers": {
    "github": {
      "command": "npx",
      "args": ["-y", "@iflow-mcp/server-github"],
      "env": {
        "GITHUB_PERSONAL_ACCESS_TOKEN": "..."
      }
    }
  }
}
```

### 2. Add official MCP server

```bash
claude mcp add --scope user github https://api.githubcopilot.com/mcp/
```

### 3. (Optional) Uninstall npm package

```bash
npm uninstall -g @iflow-mcp/server-github
# or
npm uninstall -g @modelcontextprotocol/server-github
```

### 4. Restart Claude CLI

Exit and start a new Claude session.

## Advanced Configuration

### Custom Configuration

If you need custom settings, you can still manually edit `~/.claude/settings.local.json`:

```json
{
  "mcpServers": {
    "github": {
      "transport": "http",
      "url": "https://api.githubcopilot.com/mcp/",
      "config": {
        // Custom configuration options if needed
      }
    }
  }
}
```

### Multiple GitHub Accounts

If you need multiple GitHub accounts:

1. Use project scope for different projects:
   ```bash
   cd project-a
   claude mcp add --scope project github-work https://api.githubcopilot.com/mcp/

   cd ../project-b
   claude mcp add --scope project github-personal https://api.githubcopilot.com/mcp/
   ```

2. Authenticate each one separately when prompted

## Security Best Practices

1. **Use user scope** for personal development
2. **Use project scope** for team/shared projects
3. **Review permissions** during OAuth authorization
4. **Revoke access** at https://github.com/settings/applications if needed
5. **Don't commit** `.claude/settings.local.json` with sensitive data

## Support & Documentation

- **Claude MCP Docs**: https://docs.anthropic.com/claude/docs/mcp
- **GitHub API**: https://docs.github.com/rest
- **Claude CLI Help**: `claude --help`
- **MCP Help**: `claude mcp --help`

## Summary

✅ **Easiest method**: Just one command!
✅ **Most secure**: OAuth instead of PATs
✅ **Official**: Maintained by GitHub
✅ **Automatic**: No manual token management

**Recommended command:**
```bash
claude mcp add --scope user github https://api.githubcopilot.com/mcp/
```

That's all you need! 🎉
