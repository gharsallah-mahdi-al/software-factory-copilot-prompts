# Software Factory Copilot Prompts

A well-organized collection of AI-powered prompts for software testing, automation, and quality assurance workflows.

This directory contains reusable, generalized prompt templates for common Software Factory workflows. These prompts have been extracted from project-specific implementations and converted into templates that any team can customize and use.

## 📁 Folder Structure

The prompts are organized by **workflow and user intent** into 6 main categories:

### **1. Test Generation**

Generate test cases, user stories, and test templates from various sources.

- `manual-test-cases/` - From specs/FSD documents
- `user-stories/` - Create user stories with acceptance criteria
- `from-jira-stories/` - Generate tests directly from Jira
- `playwright-tests/` - Quick Playwright test templates

### **2. Test Automation**

Build and review test automation frameworks.

- `playwright-framework/` - Generate complete framework structure
- `playwright-code-review/` - Review test code quality

### **3. Test Execution & Analysis**

Analyze test failures and predict impact.

- `rca-test-failures/` - Root cause analysis of test failures
- `impact-analysis/` - Predict which tests will be affected by changes

### **4. Code Quality**

Review code for quality and best practices.

- `code-review/` - Code review and quality analysis

### **5. Integration & Release**

Coordinate with external tools and prepare for releases.

- `gitlab-mr-analysis/` - Analyze GitLab merge requests
- `jira-gitlab-release-analysis/` - Coordinate Jira-GitLab releases
- `azure-devops-test-import/` - Import tests to Azure DevOps

### **6. Reporting & Dashboards**

Generate reports and metrics.

- `monthly-activity-report/` - Team activity and test metrics

## 🗂️ Directory Structure

```
Software_Factory_Prompts/
├── 1-test-generation/              # Generate test cases, user stories, test templates
│   ├── manual-test-cases/
│   ├── user-stories/
│   ├── from-jira-stories/
│   └── playwright-tests/
│
├── 2-test-automation/              # Build and review test frameworks
│   ├── playwright-framework/
│   └── playwright-code-review/
│
├── 3-test-execution-analysis/      # Analyze failures and predict impact
│   ├── rca-test-failures/
│   └── impact-analysis/
│
├── 4-code-quality/                 # Code review and quality assurance
│   └── code-review/
│
├── 5-integration-release/          # External integrations and release coordination
│   ├── gitlab-mr-analysis/
│   ├── jira-gitlab-release-analysis/
│   └── azure-devops-test-import/
│
├── 6-reporting-dashboards/         # Reports and metrics
│   └── monthly-activity-report/
│
└── README.md                       # This file
```

## 🎯 Typical Workflows

### Creating Tests

1-test-generation → 2-test-automation → 3-test-execution-analysis

### Analyzing Failures

3-test-execution-analysis → (Fix issues) → 1-test-generation

### Preparing Release

5-integration-release → 6-reporting-dashboards

### Workflow Map

Choose your starting point based on your task:

- **🎫 Starting from scratch?** → Begin with [1-test-generation](./1-test-generation/)
- **⚙️ Building test automation?** → Go to [2-test-automation](./2-test-automation/)
- **🔍 Debug failing tests?** → Use [3-test-execution-analysis](./3-test-execution-analysis/)
- **🎯 Improve code?** → Visit [4-code-quality](./4-code-quality/)
- **🔗 Coordinating teams?** → Head to [5-integration-release](./5-integration-release/)
- **📊 Reporting results?** → Check [6-reporting-dashboards](./6-reporting-dashboards/)

## 🚀 Quick Start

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

| Template                    | Required MCP Server(s) |
| --------------------------- | ---------------------- |
| **Jira Test Generation**    | Jira MCP               |
| **Jira-GitLab Analysis**    | Jira MCP, GitLab MCP   |
| **GitLab MR Analysis**      | GitLab MCP             |
| **Playwright Framework**    | Playwright MCP         |
| **Azure DevOps Import**     | Azure DevOps MCP       |
| **RCA Analysis**            | GitLab MCP             |
| **Impact Analysis**         | Jira MCP, GitLab MCP   |
| **Monthly Activity Report** | Jira MCP (optional)    |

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

---

## 🔐 Security Best Practices

### Never Commit Secrets

**DO NOT** commit `mcp.json` files with real tokens/credentials to version control.

### Use Environment Variables

Store sensitive values in environment variables and set them in your shell before using the prompts.

### Use .gitignore

Add to `.gitignore`:

```
mcp.json
.copilot/mcp.json
**/mcp-config.json
**/*-token.txt
```

---

## 📚 Template Categories

### 🎫 Jira Templates

- **Test Generation from Jira Stories**: Generate test cases from Jira user stories
- **Jira-GitLab Release Analysis**: Analyze Jira issues with related GitLab merge requests

### 🦊 GitLab Templates

- **Merge Request Analysis**: Analyze GitLab merge request diffs and changes

### �� Playwright Templates

- **Framework Generation**: Generate complete Playwright test automation framework
- **Test Generation Template**: Template for generating Playwright tests from scenarios
- **Code Review**: Advanced code review for TypeScript test code

### 📊 Azure DevOps Templates

- **Test Import**: Import test cases from markdown to Azure DevOps Test Plans

### 🏢 Generic Application Testing Templates

- **User Story Generation**: Generate user stories from FSD documents
- **Test Case Generation**: Generate comprehensive test cases from requirements

### 🔍 Analysis & Diagnostics Templates

- **RCA Analysis**: Perform root cause analysis on test failures
- **Impact Analysis**: Predict test maintenance needs and estimate effort for upcoming releases

### 📈 Reporting Templates

- **Monthly Activity Report**: Generate monthly activity reports from project management data

---

## 🤝 Contributing

To add new templates:

1. **Create a new folder** under the appropriate category
2. **Include the prompt file** (sanitized, no project-specific details)
3. **Create a README.md** with usage instructions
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

**Version**: 2.0  
**Last Updated**: December 2024  
**Maintainer**: Software Factory Team
