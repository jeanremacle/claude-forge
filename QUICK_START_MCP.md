# Quick Start: GitHub MCP with Claude CLI

## ⭐ Recommended: GitHub Official MCP (30 seconds!)

**This is the easiest and officially supported method:**

```bash
# One command - that's it!
claude mcp add \
  --transport http \
  --scope user \
  github \
  https://api.githubcopilot.com/mcp/
```

Then restart Claude CLI and test: `"List my GitHub repositories"`

✅ **No npm packages needed**
✅ **No token management**
✅ **OAuth authentication**
✅ **Official GitHub support**

**See [GITHUB_MCP_OFFICIAL.md](GITHUB_MCP_OFFICIAL.md) for complete documentation.**

---

## Alternative: npm Package Method (Advanced)

If you prefer using npm packages or need custom configuration:

### 1. Run the setup script

```bash
./setup-github-mcp.sh
```

Or manually:

### 2. Install MCP server

⚠️ **Note:** Use the actively maintained package:

```bash
npm install -g @iflow-mcp/server-github
```

### 3. Get GitHub token

https://github.com/settings/tokens → Generate new token (classic)

Required scopes: `repo`, `workflow`

### 4. Configure Claude

Edit `~/.claude/settings.local.json`:

```json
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
```

### 5. Restart Claude CLI

Exit and start a new session.

### 6. Test it

Ask Claude: `"List my GitHub repositories"`

## ✅ That's it!

For detailed documentation, see [GITHUB_MCP_SETUP.md](GITHUB_MCP_SETUP.md)

## 📝 Quick Examples

Once configured, you can ask Claude:

```
"Create a new issue in jeanremacle/claude-forge titled 'Add tests'"

"Show me all open PRs in my repositories"

"Get the CI workflow status for jeanremacle/claude-forge"

"Create a new branch called 'feature/api' in jeanremacle/claude-forge"

"Search for Python repositories with over 1000 stars about machine learning"

"Fork the repository anthropics/anthropic-sdk-python"
```

## 🔒 Security Tips

- Store token in environment variable instead:
  ```bash
  export GITHUB_PERSONAL_ACCESS_TOKEN="your_token"
  ```

- Add to `.gitignore`:
  ```
  .claude/settings.local.json
  ```

- Use token expiration (90 days recommended)

## 🐛 Troubleshooting

**Claude doesn't see the server?**
- Restart Claude CLI
- Check JSON syntax in settings file
- Verify token is correct

**Permission denied?**
- Check token scopes include `repo` and `workflow`
- Regenerate token if needed

**Server not found?**
```bash
npm install -g @iflow-mcp/server-github
```

## 📚 More Info

- Full guide: [GITHUB_MCP_SETUP.md](GITHUB_MCP_SETUP.md)
- MCP docs: https://modelcontextprotocol.io/
- GitHub API: https://docs.github.com/rest
