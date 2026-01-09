#!/bin/bash
set -e

# Setup script for GitHub MCP Server with Claude CLI
# This script helps configure the GitHub MCP server for global use with Claude

echo "=========================================="
echo "GitHub MCP Server Setup for Claude CLI"
echo "=========================================="
echo ""

# Check if Node.js/npm is installed
if ! command -v npm &> /dev/null; then
    echo "❌ Error: npm is not installed"
    echo "Please install Node.js first: https://nodejs.org/"
    exit 1
fi

echo "✓ npm is installed"

# Check if Claude config directory exists
CLAUDE_DIR="$HOME/.claude"
if [ ! -d "$CLAUDE_DIR" ]; then
    echo "❌ Error: Claude directory not found at $CLAUDE_DIR"
    echo "Please run Claude CLI at least once to create the directory"
    exit 1
fi

echo "✓ Claude directory found at $CLAUDE_DIR"

# Install GitHub MCP server
echo ""
echo "Installing GitHub MCP server (@iflow-mcp/server-github)..."
echo "Note: Using actively maintained package (old @modelcontextprotocol/server-github is deprecated)"
if npm install -g @iflow-mcp/server-github; then
    echo "✓ GitHub MCP server installed successfully"
else
    echo "⚠️  Global installation failed, trying local installation..."
    mkdir -p "$HOME/.mcp/servers"
    cd "$HOME/.mcp/servers"
    npm install @iflow-mcp/server-github
    echo "✓ GitHub MCP server installed locally"
fi

# Get GitHub token from user
echo ""
echo "=========================================="
echo "GitHub Personal Access Token"
echo "=========================================="
echo ""
echo "You need a GitHub Personal Access Token with these scopes:"
echo "  - repo (Full control of repositories)"
echo "  - workflow (Update GitHub Actions)"
echo ""
echo "Create one at: https://github.com/settings/tokens"
echo ""
read -p "Enter your GitHub Personal Access Token: " -s GITHUB_TOKEN
echo ""

if [ -z "$GITHUB_TOKEN" ]; then
    echo "❌ Error: No token provided"
    exit 1
fi

# Backup existing settings
SETTINGS_FILE="$CLAUDE_DIR/settings.local.json"
if [ -f "$SETTINGS_FILE" ]; then
    echo ""
    echo "Backing up existing settings..."
    cp "$SETTINGS_FILE" "$SETTINGS_FILE.backup.$(date +%Y%m%d_%H%M%S)"
    echo "✓ Backup created"
fi

# Create or update settings file
echo ""
echo "Configuring Claude CLI..."

# Read existing settings if they exist
if [ -f "$SETTINGS_FILE" ]; then
    # Merge with existing settings using Python
    python3 << EOF
import json
import sys

settings_file = "$SETTINGS_FILE"
github_token = "$GITHUB_TOKEN"

# Read existing settings
try:
    with open(settings_file, 'r') as f:
        settings = json.load(f)
except:
    settings = {}

# Add MCP server configuration
if 'mcpServers' not in settings:
    settings['mcpServers'] = {}

settings['mcpServers']['github'] = {
    'command': 'npx',
    'args': ['-y', '@iflow-mcp/server-github'],
    'env': {
        'GITHUB_PERSONAL_ACCESS_TOKEN': github_token
    }
}

# Ensure permissions include git commands
if 'permissions' not in settings:
    settings['permissions'] = {}
if 'allow' not in settings['permissions']:
    settings['permissions']['allow'] = []

# Add git permissions if not already present
git_perms = [
    'Bash(git init:*)',
    'Bash(git add:*)',
    'Bash(git commit:*)',
    'Bash(git push:*)',
    'Bash(gh:*)'
]

for perm in git_perms:
    if perm not in settings['permissions']['allow']:
        settings['permissions']['allow'].append(perm)

# Write updated settings
with open(settings_file, 'w') as f:
    json.dump(settings, f, indent=2)

print("✓ Settings updated successfully")
EOF

else
    # Create new settings file
    cat > "$SETTINGS_FILE" << EOF
{
  "mcpServers": {
    "github": {
      "command": "npx",
      "args": [
        "-y",
        "@iflow-mcp/server-github"
      ],
      "env": {
        "GITHUB_PERSONAL_ACCESS_TOKEN": "$GITHUB_TOKEN"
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
    echo "✓ Settings file created"
fi

# Verify configuration
echo ""
echo "Verifying configuration..."
if command -v npx &> /dev/null; then
    echo "✓ npx is available"
else
    echo "⚠️  Warning: npx not found in PATH"
fi

# Test if server can be loaded
echo ""
echo "Testing MCP server..."
if timeout 5s bash -c "GITHUB_PERSONAL_ACCESS_TOKEN='$GITHUB_TOKEN' npx -y @iflow-mcp/server-github --help" &> /dev/null; then
    echo "✓ MCP server is working"
else
    echo "⚠️  Could not verify MCP server (this might be normal)"
fi

echo ""
echo "=========================================="
echo "✅ Setup Complete!"
echo "=========================================="
echo ""
echo "Next steps:"
echo "1. Restart Claude CLI (exit and start a new session)"
echo "2. Try asking Claude:"
echo "   - \"List my GitHub repositories\""
echo "   - \"Create an issue in jeanremacle/claude-forge\""
echo "   - \"Show me recent pull requests\""
echo ""
echo "Configuration file: $SETTINGS_FILE"
echo ""
echo "For more information, see GITHUB_MCP_SETUP.md"
echo ""
echo "⚠️  Security note: Your GitHub token is stored in the config file."
echo "   Make sure this file is not committed to git!"
echo ""
