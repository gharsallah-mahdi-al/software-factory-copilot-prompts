# Software Factory Prompt Templates

This directory contains reusable, generalized prompt templates for common Software Factory workflows. These prompts have been extracted from project-specific implementations and converted into templates that any team can customize and use.

## 📦 Quick Start with APM (Recommended)

Install all Software Factory prompts as a package using APM (Agent Package Manager):

```bash
# Install APM
pip install apm-cli

# Install Software Factory prompts
apm install your-org/software-factory-prompts

# Run prompts directly
apm run impact-analysis --param jira_project="PROJ-123"
apm run test-cases --param project_code="SFAC"
```

**Benefits of APM installation**:

- ✅ One-command installation of all prompts
- ✅ Automatic MCP dependency management
- ✅ Version control and updates
- ✅ Simplified execution with `apm run`
- ✅ Team-wide consistency

See [APM Setup Guide](APM_SETUP_GUIDE.md) for complete instructions.

## 📁 Directory Structure

```
Software_Factory_Prompts/
├── Jira/                         # Jira-related prompts
│   ├── test-generation-from-jira-stories/
│   └── jira-gitlab-release-analysis/
├── GitLab/                       # GitLab-related prompts
│   └── merge-request-analysis/
├── Playwright/                   # Playwright test automation prompts
│   ├── framework-generation/
│   ├── test-generation-template/
│   └── code-review/              # NEW: Code review for Playwright TypeScript
├── Azure_DevOps/                 # Azure DevOps integration prompts
│   └── test-import/
├── Manuel_Tests_Generation/      # Generic application testing prompts
│   ├── user-story-generation/
│   └── test-case-generation/
├── Rca_Analysis/                 # Root Cause Analysis from test results
├── Impact_Analysis/              # Predictive test maintenance analysis
├── Reporting/                    # Reporting and analysis prompts
│   └── monthly-activity-report/
├── PROMPT_INVENTORY.md           # Complete prompt catalog with metadata
└── README.md                     # This file
```

## 🎯 Purpose

These templates are designed to:

- **Standardize workflows** across Software Factory teams
- **Accelerate onboarding** with ready-to-use prompts
- **Enable customization** through clear configuration guides
- **Support MCP integration** with example configurations
- **Promote best practices** for AI-assisted development

## 🚀 Quick Start

### Installation Methods

#### Method 1: APM Package Installation (Recommended)

Install all prompts as a managed package:

```bash
# Install APM
pip install apm-cli

# Set GitHub token
export GITHUB_APM_PAT="your_github_token"

# Install Software Factory prompts
apm install your-org/software-factory-prompts

# Use prompts
apm run impact-analysis --param jira_project_key="PROJ"
apm list  # See all available prompts
```

**Learn more**: [APM Setup Guide](APM_SETUP_GUIDE.md)

#### Method 2: Manual Template Installation

Browse folders and customize templates individually:

### Step 1: Choose a Template

Browse the folders above and select a prompt template that matches your workflow needs.

### Step 2: Read the README

Each template folder contains a `README.md` with:

- **Overview** of what the prompt does
- **Prerequisites** (tools, access, configurations)
- **MCP Configuration** examples
- **Customization Guide** (what to change for your project)
- **Usage Examples** (how to invoke the prompt)

### Step 3: Configure MCP (if required)

Many prompts require Model Context Protocol (MCP) server integration. See the [MCP Configuration Guide](#mcp-configuration-guide) below.

### Step 4: Customize the Prompt

Follow the customization guide in each template's README to:

- Replace placeholder values with your project specifics
- Adjust file paths and folder structures
- Configure project-specific settings

### Step 5: Use the Prompt

Copy the customized prompt into your Copilot Chat or save it as a `.md` file in your project's prompt directory.

---

## 🔧 MCP Configuration Guide

### What is MCP?

Model Context Protocol (MCP) is a standard for connecting AI assistants to external tools and data sources. Many Software Factory prompts use MCP to interact with:

- **Jira** (issue tracking)
- **GitLab** (source control, merge requests)
- **Azure DevOps** (work items, test plans)
- **Playwright** (browser automation)

### Setting Up MCP Servers

MCP servers are configured in your workspace's `mcp.json` file (or `.copilot/mcp.json`).

#### Example MCP Configuration Structure

```json
{
  "servers": {
    "ServerName": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "package-name"],
      "env": {
        "ENV_VAR": "value"
      }
    }
  }
}
```

### Required MCP Servers by Template

| Template                    | Required MCP Server(s) | Configuration Example                                                     |
| --------------------------- | ---------------------- | ------------------------------------------------------------------------- |
| **Jira Test Generation**    | Jira MCP               | [See below](#jira-mcp-configuration)                                      |
| **Jira-GitLab Analysis**    | Jira MCP, GitLab MCP   | [See below](#jira-mcp-configuration), [GitLab](#gitlab-mcp-configuration) |
| **GitLab MR Analysis**      | GitLab MCP             | [See below](#gitlab-mcp-configuration)                                    |
| **Playwright Framework**    | Playwright MCP         | [See below](#playwright-mcp-configuration)                                |
| **Azure DevOps Import**     | Azure DevOps MCP       | [See below](#azure-devops-mcp-configuration)                              |
| **RCA Analysis**            | GitLab MCP             | [See below](#gitlab-mcp-configuration)                                    |
| **Impact Analysis**         | Jira MCP, GitLab MCP   | [See below](#jira-mcp-configuration), [GitLab](#gitlab-mcp-configuration) |
| **Monthly Activity Report** | Jira MCP (optional)    | [See below](#jira-mcp-configuration)                                      |

---

## 📋 MCP Server Configuration Examples

### Jira MCP Configuration

#### Using Docker (Recommended for Corporate Networks)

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
        "--jira-personal-token=YOUR_JIRA_TOKEN_HERE"
      ],
      "env": {
        "JIRA_URL": "https://your-jira-instance.com",
        "JIRA_USERNAME": "your.email@company.com",
        "JIRA_PERSONAL_TOKEN": "YOUR_JIRA_TOKEN_HERE",
        "JIRA_SSL_VERIFY": "false"
      },
      "type": "stdio"
    }
  }
}
```

#### Using NPX (For Cloud Jira)

```json
{
  "servers": {
    "Jira": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-jira"],
      "env": {
        "JIRA_URL": "https://your-org.atlassian.net",
        "JIRA_USERNAME": "your.email@company.com",
        "JIRA_API_TOKEN": "YOUR_API_TOKEN_HERE"
      }
    }
  }
}
```

**How to Get Jira Token:**

1. Go to Jira → Profile → Personal Access Tokens
2. Create new token with appropriate scopes
3. Copy token and paste in configuration

---

### GitLab MCP Configuration

```json
{
  "servers": {
    "GitLab": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "@zereight/mcp-gitlab"],
      "env": {
        "GITLAB_PERSONAL_ACCESS_TOKEN": "YOUR_GITLAB_TOKEN_HERE",
        "GITLAB_API_URL": "https://gitlab.com/api/v4",
        "GITLAB_READ_ONLY_MODE": "true"
      }
    }
  }
}
```

**For Self-Hosted GitLab:**

```json
{
  "servers": {
    "GitLab": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "@zereight/mcp-gitlab"],
      "env": {
        "GITLAB_PERSONAL_ACCESS_TOKEN": "YOUR_GITLAB_TOKEN_HERE",
        "GITLAB_API_URL": "https://your-gitlab-instance.com/api/v4",
        "GITLAB_READ_ONLY_MODE": "true"
      }
    }
  }
}
```

**How to Get GitLab Token:**

1. Go to GitLab → Preferences → Access Tokens
2. Create personal access token with `api` and `read_api` scopes
3. Copy token and paste in configuration

---

### Playwright MCP Configuration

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

**Note:** Playwright MCP requires Playwright to be installed in your project:

```bash
npm install -D @playwright/test
npx playwright install chromium
```

---

### Azure DevOps MCP Configuration

```json
{
  "servers": {
    "AzureDevOps": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-azure-devops"],
      "env": {
        "AZURE_DEVOPS_ORG_URL": "https://dev.azure.com/your-org",
        "AZURE_DEVOPS_PAT": "YOUR_PAT_TOKEN_HERE"
      }
    }
  }
}
```

**How to Get Azure DevOps PAT:**

1. Go to Azure DevOps → User Settings → Personal Access Tokens
2. Create new token with scopes: Work Items (Read, Write), Test Management (Read, Write)
3. Copy token and paste in configuration

---

## 🔐 Security Best Practices

### Never Commit Secrets

**DO NOT** commit `mcp.json` files with real tokens/credentials to version control.

### Use Environment Variables

Store sensitive values in environment variables:

```json
{
  "servers": {
    "Jira": {
      "env": {
        "JIRA_URL": "${JIRA_URL}",
        "JIRA_USERNAME": "${JIRA_USERNAME}",
        "JIRA_PERSONAL_TOKEN": "${JIRA_TOKEN}"
      }
    }
  }
}
```

Then set environment variables in your shell:

```bash
# Windows PowerShell
$env:JIRA_URL = "https://jira.company.com"
$env:JIRA_USERNAME = "your.email@company.com"
$env:JIRA_TOKEN = "your_token_here"

# Linux/Mac
export JIRA_URL="https://jira.company.com"
export JIRA_USERNAME="your.email@company.com"
export JIRA_TOKEN="your_token_here"
```

### Use .gitignore

Add to `.gitignore`:

```
mcp.json
.copilot/mcp.json
**/mcp-config.json
**/*-token.txt
```

### Create Template Files

Commit template files with placeholders:

- `mcp.json.template`
- `mcp.json.example`

Team members copy and fill in their own values.

---

## 📚 Template Categories

### 🎫 Jira Templates

- **Test Generation from Jira Stories**: Generate test cases from Jira user stories
- **Jira-GitLab Release Analysis**: Analyze Jira issues with related GitLab merge requests

### 🦊 GitLab Templates

- **Merge Request Analysis**: Analyze GitLab merge request diffs and changes

### 🎭 Playwright Templates

- **Framework Generation**: Generate complete Playwright test automation framework
- **Test Generation Template**: Template for generating Playwright tests from scenarios
- **Code Review (TypeScript)**: Advanced code review for Page Objects, test specs, services, and utilities with severity-based prioritization

### 📊 Azure DevOps Templates

- **Test Import**: Import test cases from markdown to Azure DevOps Test Plans

### 🏢 Generic Application Testing Templates

- **User Story Generation**: Generate Azure DevOps user stories from FSD documents (generic template for any application)
- **Test Case Generation**: Generate comprehensive test cases from requirements (generic template for any application)

### � Analysis & Diagnostics Templates

- **RCA Analysis**: Perform root cause analysis on test failures from HTML/XML test results (JUnit, TestNG, Playwright, Cypress)
- **Impact Analysis**: Predict test maintenance needs and estimate effort for upcoming releases using JIRA and GitLab data

### �📈 Reporting Templates

- **Monthly Activity Report**: Generate monthly activity reports from project management data

---

## 🤝 Contributing

To add new templates:

1. **Create a new folder** under the appropriate category
2. **Include the prompt file** (sanitized, no project-specific details)
3. **Create a README.md** with:
   - Overview
   - Prerequisites
   - MCP configuration (if needed)
   - Customization guide
   - Usage examples
4. **Update this main README** to reference your template

---

## 📖 Additional Resources

- [Model Context Protocol Documentation](https://modelcontextprotocol.io/)
- [GitHub Copilot Prompt Files](https://code.visualstudio.com/docs/copilot/copilot-chat#_use-prompt-files-for-common-tasks)
- [Playwright Documentation](https://playwright.dev/)
- [Azure DevOps REST API](https://learn.microsoft.com/en-us/rest/api/azure/devops/)
- [GitLab API Documentation](https://docs.gitlab.com/ee/api/)
- [Jira REST API](https://developer.atlassian.com/cloud/jira/platform/rest/v3/)

---

## 💡 Tips for Using Templates

1. **Start Small**: Begin with one template and expand as you become comfortable
2. **Read the README**: Each template's README contains critical setup information
3. **Test MCP Connection**: Verify MCP servers are working before running prompts
4. **Customize Gradually**: Make small changes and test frequently
5. **Document Changes**: Keep notes on your customizations for future reference
6. **Share Learnings**: Contribute improvements back to the template repository

---

**Version**: 1.1  
**Last Updated**: December 2024  
**Maintainer**: Software Factory Team
