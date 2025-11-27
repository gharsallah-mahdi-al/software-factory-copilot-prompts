# Software Factory Prompts - Complete Setup Checklist

Use this checklist to ensure you have everything configured correctly.

---

## ✅ Prerequisites Checklist

### 1. GitHub Account Setup

- [ ] Active GitHub account
- [ ] GitHub Copilot subscription (individual or organization)
- [ ] Access to create Personal Access Tokens

### 2. Development Environment

- [ ] Python 3.8 or higher installed (`python --version`)
- [ ] pip package manager available (`pip --version`)
- [ ] GitHub CLI installed (`gh --version`) - Will be installed by APM if missing
- [ ] Terminal/PowerShell access

---

## 🔐 Token Configuration (CRITICAL)

### Step 1: Generate GitHub Personal Access Token

**Token Type**: Fine-grained Personal Access Token

1. **Navigate to**: [github.com/settings/personal-access-tokens/new](https://github.com/settings/personal-access-tokens/new)

2. **Configure Token**:

   ```
   Token name: APM Copilot CLI Access
   Expiration: 90 days (recommended)
   Description: Access for APM CLI and GitHub Copilot
   Resource owner: [Your GitHub username]
   Repository access: Public Repositories (read-only)
   ```

3. **Permissions Required**:

   - [x] **GitHub Copilot** → Read-only access
   - [ ] Contents (not needed for public packages)
   - [ ] Metadata (not needed for public packages)

4. **Generate and Copy Token**:
   - Click "Generate token"
   - **IMMEDIATELY COPY** the token (starts with `ghp_`)
   - Store securely (you won't see it again!)

### Step 2: Set Environment Variable

**Windows PowerShell:**

```powershell
# Temporary (current session only)
$env:GITHUB_COPILOT_PAT = "ghp_YourActualTokenHere"

# Permanent (recommended)
[System.Environment]::SetEnvironmentVariable('GITHUB_COPILOT_PAT', 'ghp_YourActualTokenHere', 'User')

# Verify it's set
echo $env:GITHUB_COPILOT_PAT
```

**Mac/Linux (Bash):**

```bash
# Temporary (current session only)
export GITHUB_COPILOT_PAT="ghp_YourActualTokenHere"

# Permanent (add to ~/.bashrc or ~/.bash_profile)
echo 'export GITHUB_COPILOT_PAT="ghp_YourActualTokenHere"' >> ~/.bashrc
source ~/.bashrc

# Verify it's set
echo $GITHUB_COPILOT_PAT
```

**Mac/Linux (Zsh):**

```zsh
# Temporary (current session only)
export GITHUB_COPILOT_PAT="ghp_YourActualTokenHere"

# Permanent (add to ~/.zshrc)
echo 'export GITHUB_COPILOT_PAT="ghp_YourActualTokenHere"' >> ~/.zshrc
source ~/.zshrc

# Verify it's set
echo $GITHUB_COPILOT_PAT
```

**Verification Checklist**:

- [ ] Token generated successfully
- [ ] Token copied and stored securely
- [ ] Environment variable set
- [ ] Environment variable verified with echo command
- [ ] New terminal session recognizes the variable (if permanent)

---

## 📦 APM Installation Checklist

### Step 3: Install APM CLI

```bash
pip install apm-cli
```

**Verification**:

- [ ] APM installed successfully
- [ ] Run `apm --version` - should show version number
- [ ] Run `apm --help` - should show command list

### Step 4: Set Up GitHub Copilot CLI Runtime

```bash
apm runtime setup copilot
```

**This command will**:

1. Check for GitHub CLI (`gh`)
2. Install GitHub Copilot extension (`gh-copilot`)
3. Configure APM to use Copilot CLI as runtime

**Verification**:

- [ ] Setup completed without errors
- [ ] Run `gh copilot --version` - should show version
- [ ] Run `apm runtime list` - should show `copilot` as active

**Common Issues**:

- ❌ "GitHub token not found" → Verify `$env:GITHUB_COPILOT_PAT` is set
- ❌ "gh command not found" → APM will try to install it, or install manually
- ❌ "Authentication failed" → Token may be invalid or expired

---

## 📥 Package Installation Checklist

### Step 5: Install Software Factory Prompts

```bash
apm install gharsallah-mahdi-al/software-factory-copilot-prompts
```

**Verification**:

- [ ] Installation completed successfully
- [ ] Run `apm deps list` - should show `software-factory-copilot-prompts`
- [ ] Run `apm list` - should show 11 available scripts

**Expected Output from `apm list`**:

```
┌────────────────────────┬───────────────────────────────────────────┐
│ Script                 │ Command                                   │
├────────────────────────┼───────────────────────────────────────────┤
│ test-cases             │ copilot --full-auto -p test-generation... │
│ user-stories           │ copilot --full-auto -p user-story-gen...  │
│ jira-tests             │ copilot --full-auto -p jira-test-gen...   │
│ impact-analysis        │ copilot --full-auto -p impact-analysis... │
│ rca-analysis           │ copilot --full-auto -p rca-analysis...    │
│ gitlab-mr              │ copilot --full-auto -p gitlab-mr-anal...  │
│ jira-gitlab-release    │ copilot --full-auto -p jira-gitlab-re...  │
│ playwright-framework   │ copilot --full-auto -p playwright-fra...  │
│ playwright-test        │ copilot --full-auto -p playwright-tes...  │
│ monthly-report         │ copilot --full-auto -p monthly-report...  │
│ azure-import           │ copilot --full-auto -p azure-test-imp...  │
└────────────────────────┴───────────────────────────────────────────┘
```

---

## 🧪 Test Your Setup

### Step 6: Run a Test Prompt

Try a simple prompt that doesn't require MCP servers:

```bash
# Preview what will be executed
apm preview test-cases

# Run a basic prompt (this will execute in Copilot CLI)
apm run test-cases --param requirements_source="Test requirement" --param project_code="TEST" --param application_name="Demo"
```

**Verification**:

- [ ] Preview shows prompt content
- [ ] Run command executes without authentication errors
- [ ] Copilot CLI starts and processes the prompt

---

## 🔌 MCP Server Configuration (Optional)

Only needed if you'll use prompts that require external integrations.

### Required MCP Servers by Prompt

| Prompt                 | MCP Servers Needed |
| ---------------------- | ------------------ |
| `test-cases`           | None               |
| `user-stories`         | None               |
| `jira-tests`           | Jira               |
| `impact-analysis`      | Jira + GitLab      |
| `rca-analysis`         | GitLab             |
| `gitlab-mr`            | GitLab             |
| `jira-gitlab-release`  | Jira + GitLab      |
| `playwright-framework` | Playwright         |
| `playwright-test`      | Playwright         |
| `monthly-report`       | Jira + GitLab      |
| `azure-import`         | Azure DevOps       |

### Jira MCP Setup

- [ ] Jira personal access token generated
- [ ] Docker installed (for mcp-atlassian container)
- [ ] MCP server configured in `.copilot/config.json` or workspace settings
- [ ] Test connection: `apm mcp test jira`

### GitLab MCP Setup

- [ ] GitLab personal access token generated
- [ ] Node.js/npx installed
- [ ] MCP server configured in workspace settings
- [ ] Test connection: `apm mcp test gitlab`

### Azure DevOps MCP Setup

- [ ] Azure DevOps PAT generated
- [ ] Organization URL configured
- [ ] MCP server configured in workspace settings
- [ ] Test connection: `apm mcp test azure-devops`

### Playwright MCP Setup

- [ ] Node.js/npx installed
- [ ] MCP server configured in workspace settings
- [ ] Test connection: `apm mcp test playwright`

**Full MCP Configuration Guide**: See [TEAM_INSTALLATION.md - Prerequisites](TEAM_INSTALLATION.md#prerequisites)

---

## ✅ Final Verification

### Run This Complete Test

```bash
# 1. Verify token
echo $env:GITHUB_COPILOT_PAT  # Should show your token

# 2. Verify APM
apm --version

# 3. Verify runtime
apm runtime list  # Should show 'copilot' as active

# 4. Verify package installation
apm deps list  # Should show software-factory-copilot-prompts

# 5. List available prompts
apm list  # Should show 11 scripts

# 6. Preview a prompt
apm preview test-cases

# 7. Test execution (simple prompt)
apm run test-cases --param requirements_source="Test" --param project_code="TEST" --param application_name="App"
```

### All Systems Go! 🚀

If all the above steps pass:

- ✅ GitHub token configured
- ✅ APM CLI installed
- ✅ Copilot runtime configured
- ✅ Software Factory prompts installed
- ✅ Able to list and run prompts

**You're ready to use all 11 Software Factory prompts!**

---

## 🆘 Troubleshooting Quick Reference

| Error                        | Solution                                                               |
| ---------------------------- | ---------------------------------------------------------------------- |
| "apm: command not found"     | `pip install apm-cli` or add Python Scripts to PATH                    |
| "GITHUB_COPILOT_PAT not set" | Set environment variable with your token                               |
| "Authentication failed"      | Regenerate token, ensure GitHub Copilot permission                     |
| "gh: command not found"      | Install GitHub CLI or run `apm runtime setup copilot`                  |
| "No such script"             | Run `apm install gharsallah-mahdi-al/software-factory-copilot-prompts` |
| "MCP server not found"       | Configure required MCP server for that specific prompt                 |
| Token expired                | Regenerate token at GitHub settings                                    |

---

## 📚 Next Steps

After completing this checklist:

1. **Explore Prompts**: Review [TEAM_INSTALLATION.md](TEAM_INSTALLATION.md) for prompt usage examples
2. **Read Documentation**: Check individual prompt README files for detailed usage
3. **Configure MCP Servers**: Set up integrations for Jira, GitLab, etc. as needed
4. **Run Workflows**: Start using prompts for your testing workflows

---

## 📞 Need Help?

- **Setup Issues**: Check [TEAM_INSTALLATION.md - Troubleshooting](TEAM_INSTALLATION.md#troubleshooting)
- **APM Documentation**: https://github.com/danielmeppiel/apm
- **GitHub Token Guide**: https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/creating-a-personal-access-token
- **Software Factory Team**: Contact your team lead for assistance

**Setup completed successfully?** Share your success with the team! 🎉
