# Software Factory Prompts - Team Installation Guide

## 🎯 For Software Factory Team Members

This repository has been packaged with APM (Agent Package Manager) for easy installation and use across the team.

---

## 📦 Quick Installation

### Step 1: Generate GitHub Personal Access Token

**Required for APM runtime setup and prompt execution**

1. Go to [github.com/settings/personal-access-tokens/new](https://github.com/settings/personal-access-tokens/new)
2. Create a **Fine-grained Personal Access Token** with:

   - **Token name**: `APM Copilot CLI Access`
   - **Expiration**: 90 days (or your preference)
   - **Resource owner**: Your GitHub account
   - **Repository access**: Public Repositories (read-only)
   - **Permissions**:
     - ✅ **GitHub Copilot**: Read-only access
     - ✅ No other permissions needed for public packages

3. Click **Generate token** and copy it immediately

4. Set the environment variable:

**PowerShell (Windows):**

```powershell
$env:GITHUB_COPILOT_PAT = "ghp_your_token_here"

# Make it permanent (optional):
[System.Environment]::SetEnvironmentVariable('GITHUB_COPILOT_PAT', 'ghp_your_token_here', 'User')
```

**Bash/Zsh (Mac/Linux):**

```bash
export GITHUB_COPILOT_PAT="ghp_your_token_here"

# Make it permanent - add to ~/.bashrc or ~/.zshrc:
echo 'export GITHUB_COPILOT_PAT="ghp_your_token_here"' >> ~/.bashrc
```

> **⚠️ Important**: Keep this token secure! Never commit it to repositories.

> **📝 Note**: If installing private APM packages, also set `GITHUB_APM_PAT` with the same process.

### Step 2: Install APM CLI

```bash
pip install apm-cli
```

### Step 3: Set Up GitHub Copilot CLI Runtime

```bash
apm runtime setup copilot
```

This installs and configures GitHub Copilot CLI for executing prompts.

### Step 4: Install Software Factory Prompts

```bash
apm install gharsallah-mahdi-al/software-factory-copilot-prompts
```

That's it! All 11 prompts are now installed and ready to use.

---

## 🚀 Using the Prompts

### List Available Prompts

```bash
apm list
```

You'll see 11 available prompts:

- **test-cases** - Generate comprehensive manual test cases
- **user-stories** - Generate Azure DevOps user stories from FSD
- **jira-tests** - Generate test cases from Jira stories
- **impact-analysis** - Predict test maintenance needs for releases
- **rca-analysis** - Root cause analysis on test failures
- **gitlab-mr** - Analyze GitLab merge requests
- **jira-gitlab-release** - Cross-platform release analysis
- **playwright-framework** - Generate complete Playwright framework
- **playwright-test** - Generate individual Playwright tests
- **monthly-report** - Generate monthly activity reports
- **azure-import** - Import tests to Azure DevOps Test Plans

### Run a Prompt

**Example: Impact Analysis**

```bash
apm run impact-analysis \
  --param jira_project_key="SFAC" \
  --param gitlab_project_id="456" \
  --param release_version="2.1.0"
```

**Example: Generate Test Cases**

```bash
apm run test-cases \
  --param requirements_source="docs/requirements.md" \
  --param project_code="SFAC" \
  --param application_name="Payment Gateway"
```

**Example: RCA Analysis**

```bash
apm run rca-analysis \
  --param test_results_directory="./test-results/" \
  --param gitlab_project_id="456" \
  --param lookback_days="7"
```

---

## 🔧 Prerequisites

### Required MCP Servers

Some prompts require MCP (Model Context Protocol) servers. Install based on what you need:

#### Jira MCP (Required for: jira-tests, impact-analysis, monthly-report)

```json
{
  "servers": {
    "Jira": {
      "command": "docker",
      "args": [
        "run",
        "--rm",
        "-i",
        "-e",
        "JIRA_URL",
        "-e",
        "JIRA_USERNAME",
        "-e",
        "JIRA_SSL_VERIFY",
        "mcp-atlassian:latest",
        "--jira-personal-token=YOUR_TOKEN"
      ],
      "env": {
        "JIRA_URL": "https://your-jira-instance.com",
        "JIRA_USERNAME": "your.email@company.com",
        "JIRA_SSL_VERIFY": "false"
      },
      "type": "stdio"
    }
  }
}
```

#### GitLab MCP (Required for: gitlab-mr, rca-analysis, impact-analysis)

```json
{
  "servers": {
    "GitLab": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "@zereight/mcp-gitlab"],
      "env": {
        "GITLAB_PERSONAL_ACCESS_TOKEN": "YOUR_TOKEN",
        "GITLAB_API_URL": "https://gitlab.com/api/v4"
      }
    }
  }
}
```

#### Azure DevOps MCP (Required for: azure-import)

```json
{
  "servers": {
    "AzureDevOps": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-azure-devops"],
      "env": {
        "AZURE_DEVOPS_ORG_URL": "https://dev.azure.com/your-org",
        "AZURE_DEVOPS_PAT": "YOUR_PAT_TOKEN"
      }
    }
  }
}
```

#### Playwright MCP (Required for: playwright-framework)

```json
{
  "servers": {
    "playwright": {
      "command": "npx",
      "args": ["@playwright/mcp@latest"],
      "type": "stdio"
    }
  }
}
```

**Full MCP configuration guide**: See [main README.md](README.md#mcp-configuration-guide)

---

## 📚 Detailed Documentation

Each prompt has detailed documentation in its original folder:

- **Impact Analysis**: [Impact_Analysis/README.md](Impact_Analysis/README.md)
- **RCA Analysis**: [Rca_Analysis/README.md](Rca_Analysis/README.md)
- **Test Generation**: [Manuel_Tests_Generation/test-case-generation/README.md](Manuel_Tests_Generation/test-case-generation/README.md)
- **User Stories**: [Manuel_Tests_Generation/user-story-generation/README.md](Manuel_Tests_Generation/user-story-generation/README.md)
- And more...

**Complete catalog**: [PROMPT_INVENTORY.md](PROMPT_INVENTORY.md)

---

## 🔄 Updating Prompts

When new versions are released:

```bash
# Update to latest version
apm update software-factory-copilot-prompts

# Or update all packages
apm update
```

---

## 💡 Tips

1. **Preview Before Running**: Use `apm preview <prompt-name>` to see what will be executed
2. **Check Dependencies**: Run `apm deps list` to see installed packages
3. **Configuration Files**: Many prompts use JSON config files (e.g., `impact_config.json`) - examples are in the documentation

---

## 🐛 Troubleshooting

### "apm: command not found"

```bash
pip show apm-cli
python -m pip install apm-cli
```

### "GitHub token not found" or "Authentication failed"

```bash
# Verify token is set
echo $env:GITHUB_COPILOT_PAT  # PowerShell
echo $GITHUB_COPILOT_PAT       # Bash/Zsh

# If empty, set it again:
$env:GITHUB_COPILOT_PAT = "ghp_your_token_here"

# Then retry runtime setup:
apm runtime setup copilot
```

### "Copilot CLI not found" when running prompts

```bash
# Verify GitHub Copilot CLI is installed
gh copilot --version

# If not found, run setup again:
apm runtime setup copilot

# Or install manually:
gh extension install github/gh-copilot
```

### "No such prompt"

```bash
# Verify installation
apm deps list

# Reinstall if needed
apm uninstall software-factory-copilot-prompts
apm install gharsallah-mahdi-al/software-factory-copilot-prompts
```

### "MCP server not found"

Check that the required MCP server is configured in your workspace. See [MCP Configuration Guide](README.md#mcp-configuration-guide).

### Token expired

GitHub tokens expire based on your settings. If you get authentication errors:

1. Generate a new token at [github.com/settings/personal-access-tokens](https://github.com/settings/personal-access-tokens)
2. Update your environment variable
3. Restart your terminal session

---

## 📞 Support

- **Questions**: Contact the Software Factory team
- **Issues**: Open an issue on GitHub
- **Documentation**: Check [APM_SETUP_GUIDE.md](APM_SETUP_GUIDE.md) for advanced usage

---

## 🎓 Learning Resources

- **APM Documentation**: https://github.com/danielmeppiel/apm
- **AI-Native Development**: https://danielmeppiel.github.io/awesome-ai-native/
- **MCP Protocol**: https://modelcontextprotocol.io/

---

**Happy Testing!** 🚀
