# APM Setup Guide for Software Factory Prompts

This guide will help you convert the Software Factory Prompts repository into an APM-compatible package that can be shared and installed across teams.

## 🎯 What APM Provides

APM (Agent Package Manager) transforms your prompts into **installable packages** similar to npm:

```bash
# Teams can install your prompts with one command:
apm install your-org/software-factory-prompts

# Then run them directly:
apm run impact-analysis --param jira_project="PROJ-123"
apm run rca-analysis --param test_results="./test-results/"
```

## 📋 Prerequisites

### 1. Install APM

**Option A: Python Installation (Recommended for Windows)**

```powershell
pip install apm-cli
apm --version
```

**Option B: Manual Binary Download**

1. Visit: https://github.com/danielmeppiel/apm/releases/latest
2. Download: `apm-windows-x86_64.zip`
3. Extract and add to PATH

### 2. Setup GitHub Token

APM needs a GitHub token to access packages:

```powershell
# Create Personal Access Token at:
# https://github.com/settings/personal-access-tokens/new

# Set environment variable
$env:GITHUB_APM_PAT = "ghp_your_token_here"

# For persistent setup, add to PowerShell profile:
notepad $PROFILE
# Add: $env:GITHUB_APM_PAT = "ghp_your_token_here"
```

**Token Permissions Required**:

- Repository: Read access to repositories you want to share

## 🔄 Conversion Steps

### Step 1: Convert Prompt Files to APM Format

Each prompt needs:

1. Renamed to `.prompt.md` extension
2. YAML frontmatter added
3. Moved to `.apm/prompts/` directory

#### File Conversion Mapping

| Current Location                                          | New Location                                   | Status        |
| --------------------------------------------------------- | ---------------------------------------------- | ------------- |
| `Impact_Analysis/prompt.md`                               | `.apm/prompts/impact-analysis.prompt.md`       | ✅ To convert |
| `Rca_Analysis/prompt_updated.md`                          | `.apm/prompts/rca-analysis.prompt.md`          | ✅ To convert |
| `Manuel_Tests_Generation/test-case-generation/prompt.md`  | `.apm/prompts/test-generation.prompt.md`       | ✅ To convert |
| `Manuel_Tests_Generation/user-story-generation/prompt.md` | `.apm/prompts/user-story-generation.prompt.md` | ✅ To convert |
| `Jira/test-generation-from-jira-stories/prompt.md`        | `.apm/prompts/jira-test-generation.prompt.md`  | ✅ To convert |
| `GitLab/merge-request-analysis/prompt.md`                 | `.apm/prompts/gitlab-mr-analysis.prompt.md`    | ✅ To convert |
| `Playwright/framework-generation/prompt.md`               | `.apm/prompts/playwright-framework.prompt.md`  | ✅ To convert |
| `Reporting/monthly-activity-report/prompt.md`             | `.apm/prompts/monthly-report.prompt.md`        | ✅ To convert |
| `Azure_DevOps/test-import/prompt.md`                      | `.apm/prompts/azure-test-import.prompt.md`     | ✅ To convert |

#### Example Conversion

**Before** (Impact_Analysis/prompt.md):

```markdown
# Impact Analysis - Predictive Test Maintenance

## Overview

This prompt analyzes...
```

**After** (.apm/prompts/impact-analysis.prompt.md):

```yaml
---
description: Predict test maintenance needs and estimate effort for upcoming releases
version: "1.0.0"
author: Software Factory Team
input:
  - jira_project_key
  - gitlab_project_id
  - release_version
mcp:
  - jira
  - gitlab
config_file: impact_config.json
---
# Impact Analysis - Predictive Test Maintenance

## Overview
This prompt analyzes...
```

### Step 2: Add Frontmatter to Each Prompt

Each prompt file needs YAML frontmatter. Here are templates for each:

#### Impact Analysis Frontmatter

```yaml
---
description: Predict test maintenance needs and estimate effort for upcoming releases
version: "1.0.0"
author: Software Factory Team
input:
  - jira_project_key
  - gitlab_project_id
  - release_version
mcp:
  - jira
  - gitlab
config_file: impact_config.json
---
```

#### RCA Analysis Frontmatter

```yaml
---
description: Perform root cause analysis on test failures from HTML/XML results
version: "1.0.0"
author: Software Factory Team
input:
  - test_results_directory
  - gitlab_project_id
  - lookback_days
mcp:
  - gitlab
config_file: rca_config.json
---
```

#### Test Generation Frontmatter

```yaml
---
description: Generate comprehensive manual test cases from requirements
version: "2.0.0"
author: Software Factory Team
input:
  - requirements_source
  - project_code
  - application_name
config_file: test-generation-config.json
---
```

#### User Story Generation Frontmatter

```yaml
---
description: Generate Azure DevOps user stories from FSD documents
version: "2.0.0"
author: Software Factory Team
input:
  - fsd_document_path
  - project_code
  - application_name
---
```

#### Jira Test Generation Frontmatter

```yaml
---
description: Generate test cases from Jira user stories
version: "1.0.0"
author: Software Factory Team
input:
  - jira_project_key
  - story_keys
mcp:
  - jira
config_file: config.json
---
```

#### GitLab MR Analysis Frontmatter

```yaml
---
description: Analyze GitLab merge requests and code changes
version: "1.0.0"
author: Software Factory Team
input:
  - gitlab_project_id
  - source_branch
  - target_branch
mcp:
  - gitlab
---
```

#### Playwright Framework Frontmatter

```yaml
---
description: Generate complete Playwright test automation framework
version: "1.0.0"
author: Software Factory Team
input:
  - application_name
  - base_url
  - test_scenarios
mcp:
  - playwright
---
```

#### Monthly Report Frontmatter

```yaml
---
description: Generate monthly activity reports from project data
version: "1.0.0"
author: Software Factory Team
input:
  - project_name
  - report_period
  - data_sources
mcp:
  - jira
---
```

#### Azure DevOps Test Import Frontmatter

```yaml
---
description: Import test cases to Azure DevOps Test Plans
version: "1.0.0"
author: Software Factory Team
input:
  - test_plan_id
  - source_directory
  - organization_url
mcp:
  - azure-devops
config_file: azure-testplan-config.json
---
```

### Step 3: Create Context Files (Optional)

Context files provide background information that all prompts can reference:

#### .apm/context/mcp-configuration.context.md

```markdown
---
description: MCP server configuration examples for Software Factory tools
---

# MCP Configuration Guide

## Jira MCP Configuration

### Docker-based (For Corporate Networks)

\`\`\`json
{
"servers": {
"Jira": {
"command": "docker",
"args": ["run", "--rm", "-i", "-e", "JIRA_URL", "-e", "JIRA_USERNAME",
"-e", "JIRA_SSL_VERIFY", "mcp-atlassian:latest",
"--jira-personal-token=YOUR_TOKEN"],
"env": {
"JIRA_URL": "https://your-jira-instance.com",
"JIRA_USERNAME": "your.email@company.com",
"JIRA_SSL_VERIFY": "false"
},
"type": "stdio"
}
}
}
\`\`\`

## GitLab MCP Configuration

\`\`\`json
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
\`\`\`

[See main README.md for complete MCP configuration guide]
```

### Step 4: Run Conversion Script

You can manually copy each file or use this PowerShell script:

```powershell
# conversion-script.ps1

# Impact Analysis
Copy-Item "Impact_Analysis\prompt.md" ".apm\prompts\impact-analysis.prompt.md"

# RCA Analysis
Copy-Item "Rca_Analysis\prompt_updated.md" ".apm\prompts\rca-analysis.prompt.md"

# Test Generation
Copy-Item "Manuel_Tests_Generation\test-case-generation\prompt.md" ".apm\prompts\test-generation.prompt.md"
Copy-Item "Manuel_Tests_Generation\user-story-generation\prompt.md" ".apm\prompts\user-story-generation.prompt.md"

# Jira Test Generation
Copy-Item "Jira\test-generation-from-jira-stories\prompt.md" ".apm\prompts\jira-test-generation.prompt.md"

# GitLab MR Analysis
Copy-Item "GitLab\merge-request-analysis\prompt.md" ".apm\prompts\gitlab-mr-analysis.prompt.md"

# Playwright Framework
Copy-Item "Playwright\framework-generation\prompt.md" ".apm\prompts\playwright-framework.prompt.md"

# Monthly Report
Copy-Item "Reporting\monthly-activity-report\prompt.md" ".apm\prompts\monthly-report.prompt.md"

# Azure DevOps
Copy-Item "Azure_DevOps\test-import\prompt.md" ".apm\prompts\azure-test-import.prompt.md"

Write-Host "✅ Files copied! Now add YAML frontmatter to each .prompt.md file"
```

## 🧪 Testing APM Setup

### Step 1: Compile Prompts

```powershell
# Navigate to repository root
cd C:\Users\mahdi.gharsallah\Documents\Copilot-Prompts\Software_Factory_Prompts

# Compile prompts into AGENTS.md
apm compile

# Verify compilation
apm compile --verbose
```

Expected output:

```
✅ Discovered 9 prompts
✅ Generated AGENTS.md
✅ All prompts validated
```

### Step 2: List Available Scripts

```powershell
apm list
```

Expected output:

```
Available scripts:
  test-cases         Generate comprehensive manual test cases
  user-stories       Generate Azure DevOps user stories
  impact-analysis    Predict test maintenance needs
  rca-analysis       Perform root cause analysis
  ...
```

### Step 3: Test a Prompt Locally

```powershell
# Test impact analysis prompt
apm run impact-analysis --param jira_project_key="TEST" --param gitlab_project_id="123"

# Or preview without executing
apm preview impact-analysis --param jira_project_key="TEST"
```

## 📦 Publishing to GitHub

### Step 1: Commit APM Structure

```powershell
git add apm.yml
git add .apm/
git commit -m "feat: Add APM package structure for distributable prompts"
git push origin main
```

### Step 2: Create Release (Optional)

```powershell
# Tag version
git tag v1.1.0
git push origin v1.1.0
```

### Step 3: Test Remote Installation

On another machine or in a test directory:

```powershell
# Install from GitHub
apm install your-org/software-factory-prompts

# List installed prompts
apm deps list

# Run installed prompt
apm run impact-analysis --param jira_project_key="PROJ"
```

## 🚀 Usage for Teams

Once published, teams can use your prompts:

### Installation

```bash
# Install package
apm install your-org/software-factory-prompts

# Install with specific version
apm install your-org/software-factory-prompts@1.1.0

# Install from branch
apm install your-org/software-factory-prompts@develop
```

### Running Prompts

```bash
# Generate test cases
apm run test-cases \
  --param requirements_source="docs/requirements.md" \
  --param project_code="SFAC" \
  --param application_name="Payment Gateway"

# Impact analysis
apm run impact-analysis \
  --param jira_project_key="SFAC" \
  --param gitlab_project_id="456" \
  --param release_version="2.1.0"

# RCA analysis
apm run rca-analysis \
  --param test_results_directory="./test-results/" \
  --param gitlab_project_id="456"
```

### Updating Package

```bash
# Pull latest version
apm update software-factory-prompts

# Update all packages
apm update
```

## 📚 Additional Resources

- **APM Documentation**: https://github.com/danielmeppiel/apm
- **AI-Native Development Guide**: https://danielmeppiel.github.io/awesome-ai-native/
- **MCP Protocol**: https://modelcontextprotocol.io/

## 🎯 Next Steps

1. ✅ Install APM CLI
2. ✅ Create apm.yml (already done!)
3. ⬜ Convert prompt files to .prompt.md format
4. ⬜ Add YAML frontmatter to each prompt
5. ⬜ Test with `apm compile`
6. ⬜ Commit and push to GitHub
7. ⬜ Test remote installation
8. ⬜ Share with Software Factory team!

## 💡 Tips

- **Keep original folders**: Original folders (Impact_Analysis/, Rca_Analysis/) can stay for documentation
- **Version control**: Use semantic versioning in apm.yml
- **Config files**: Keep JSON config files in original locations, reference them in prompts
- **README updates**: Update main README.md with APM installation instructions

## 🐛 Troubleshooting

### "apm: command not found"

```powershell
# Verify Python installation
pip show apm-cli

# Try running directly
python -m apm --version
```

### "No prompts discovered"

```powershell
# Check file extensions
Get-ChildItem .apm\prompts\*.prompt.md

# Verify YAML frontmatter format
```

### "Compilation failed"

```powershell
# Run verbose mode for details
apm compile --verbose

# Check for YAML syntax errors in frontmatter
```

---

**Ready to start?** Follow the conversion steps above, and you'll have a shareable APM package for the entire Software Factory team!
