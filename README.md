# Software Factory Copilot Prompts# Software Factory Prompt Templates



A well-organized collection of AI-powered prompts for software testing, automation, and quality assurance workflows.This directory contains reusable, generalized prompt templates for common Software Factory workflows. These prompts have been extracted from project-specific implementations and converted into templates that any team can customize and use.



## 📁 Folder Structure## 📦 Quick Start with APM (Recommended)



The prompts are organized by **workflow and user intent** into 6 main categories:Install all Software Factory prompts as a package using APM (Agent Package Manager):



### **1. Test Generation** ```bash

Generate test cases, user stories, and test templates from various sources.# Install APM

- `manual-test-cases/` - From specs/FSD documentspip install apm-cli

- `user-stories/` - Create user stories with acceptance criteria

- `from-jira-stories/` - Generate tests directly from Jira# Install Software Factory prompts

- `playwright-tests/` - Quick Playwright test templatesapm install your-org/software-factory-prompts



### **2. Test Automation**# Run prompts directly

Build and review test automation frameworks.apm run impact-analysis --param jira_project="PROJ-123"

- `playwright-framework/` - Generate complete framework structureapm run test-cases --param project_code="SFAC"

- `playwright-code-review/` - Review test code quality```



### **3. Test Execution & Analysis****Benefits of APM installation**:

Analyze test failures and predict impact.

- `rca-test-failures/` - Root cause analysis of test failures- ✅ One-command installation of all prompts

- `impact-analysis/` - Predict which tests will be affected by changes- ✅ Automatic MCP dependency management

- ✅ Version control and updates

### **4. Code Quality**- ✅ Simplified execution with `apm run`

Review code for quality and best practices.- ✅ Team-wide consistency

- `code-review/` - Code review and quality analysis

See [APM Setup Guide](APM_SETUP_GUIDE.md) for complete instructions.

### **5. Integration & Release**

Coordinate with external tools and prepare for releases.## 📁 Directory Structure (Reorganized)

- `gitlab-mr-analysis/` - Analyze GitLab merge requests

- `jira-gitlab-release-analysis/` - Coordinate Jira-GitLab releasesThe prompts are now organized by **workflow and user intent** rather than by tool. This makes it easier to navigate and find exactly what you need for your testing workflow.

- `azure-devops-test-import/` - Import tests to Azure DevOps

```

### **6. Reporting & Dashboards**Software_Factory_Prompts/

Generate reports and metrics.│

- `monthly-activity-report/` - Team activity and test metrics├── 1-test-generation/              # Generate test cases, user stories, test templates

│   ├── manual-test-cases/          # From specs/FSD documents

## 🚀 Usage│   ├── user-stories/               # Create user stories with acceptance criteria

│   ├── from-jira-stories/          # Generate tests directly from Jira

Each prompt folder contains:│   └── playwright-tests/           # Quick Playwright test templates

- **prompt.md** - The main prompt content│

- **README.md** - Instructions for use and customization├── 2-test-automation/              # Build and review test frameworks

- **examples/** - Sample outputs (if applicable)│   ├── playwright-framework/       # Generate complete framework structure

- **config/** - Configuration examples (if applicable)│   └── playwright-code-review/     # Review test code quality

│

### Quick Start├── 3-test-execution-analysis/      # Analyze failures and predict impact

│   ├── rca-test-failures/          # Root cause analysis of test failures

1. Navigate to the category that matches your task│   └── impact-analysis/            # Predict which tests will be affected

2. Read the folder's `README.md`│

3. Copy the `prompt.md` content├── 4-code-quality/                 # Code review and quality assurance

4. Paste into GitHub Copilot Chat or your preferred AI tool│   └── code-review/                # Review code for quality and best practices

5. Follow the instructions in the prompt│

├── 5-integration-release/          # External integrations and release coordination

## 📚 Typical Workflows│   ├── gitlab-mr-analysis/         # Analyze GitLab merge requests

│   ├── jira-gitlab-release-analysis/  # Coordinate Jira-GitLab releases

### Creating Tests│   └── azure-devops-test-import/   # Import tests to Azure DevOps

```│

1-test-generation → 2-test-automation → 3-test-execution-analysis├── 6-reporting-dashboards/         # Reports and metrics

```│   └── monthly-activity-report/    # Team activity and test metrics

│

### Analyzing Failures├── .apm/                           # APM package configuration

```├── docs/                           # Documentation files

3-test-execution-analysis → (Fix issues) → 1-test-generation├── PROMPT_INVENTORY.md             # Complete prompt catalog with metadata

```└── README.md                       # This file

```

### Preparing Release

```### Workflow Map

5-integration-release → 6-reporting-dashboards

```Choose your starting point based on your task:



## 🔗 Integration with External Tools- **🎫 Starting from scratch?** → Begin with [1-test-generation](./1-test-generation/)

- **⚙️ Building test automation?** → Go to [2-test-automation](./2-test-automation/)

Some prompts require access to external systems:- **🔍 Debug failing tests?** → Use [3-test-execution-analysis](./3-test-execution-analysis/)

- **Jira** - For `from-jira-stories` and `jira-gitlab-release-analysis`- **🎯 Improve code?** → Visit [4-code-quality](./4-code-quality/)

- **GitLab** - For `gitlab-mr-analysis` and `jira-gitlab-release-analysis`- **🔗 Coordinating teams?** → Head to [5-integration-release](./5-integration-release/)

- **Azure DevOps** - For `azure-devops-test-import`- **📊 Reporting results?** → Check [6-reporting-dashboards](./6-reporting-dashboards/)



Configure access tokens and API credentials as described in each prompt's README.## 🎯 Purpose



## 📝 ContributingThese templates are designed to:



To add or modify prompts:- **Standardize workflows** across Software Factory teams

1. Follow the existing folder structure- **Accelerate onboarding** with ready-to-use prompts

2. Include a `README.md` with instructions- **Enable customization** through clear configuration guides

3. Keep prompts generic and customizable- **Support MCP integration** with example configurations

4. Test prompts before committing- **Promote best practices** for AI-assisted development



---## 🚀 Quick Start



**Last Updated:** December 2024  ### Installation Methods

**Structure Version:** 2.0 (Workflow-centric organization)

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
