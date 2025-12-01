# Jira-GitLab Release Analysis Template

## 📋 Overview

Analyze Jira issues and related GitLab merge requests for release validation and change tracking.

## ✅ Prerequisites

- Jira MCP Server configured
- GitLab MCP Server configured
- Access to both Jira and GitLab projects
- Release/Sprint identifiers

## 🔧 MCP Configuration

### Jira + GitLab MCPs

```json
{
  "mcpServers": {
    "jira": {
      "type": "docker",
      "image": "mcp/jira:latest",
      "env": {
        "JIRA_URL": "<YOUR_JIRA_INSTANCE>",
        "JIRA_API_TOKEN": "<YOUR_TOKEN>"
      }
    },
    "gitlab": {
      "type": "npx",
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-gitlab"],
      "env": {
        "GITLAB_PERSONAL_ACCESS_TOKEN": "<YOUR_TOKEN>",
        "GITLAB_API_URL": "https://<YOUR_GITLAB_INSTANCE>/api/v4"
      }
    }
  }
}
```

## 📝 Customization Guide

### Step 1: Define Analysis Scope

- Jira project key: `<YOUR_PROJECT_KEY>`
- Release/Sprint: `<RELEASE_VERSION>`
- GitLab project ID: `<PROJECT_ID>`

### Step 2: Run Analysis

```
Analyze all Jira issues in status "Ready for Production" from project <YOUR_PROJECT_KEY>
and find related GitLab merge requests targeting branch "rc"
```

## 🚀 Usage

```
For each Jira issue found:
1. Search for merge requests in GitLab project <PROJECT_ID>
2. Retrieve diff and generate summary
3. Present issue details with code changes
```

## 📤 Output Format

For each Jira issue:

- **Jira Key & Summary**
- **Status, Priority & Assignee**
- **Related Merge Requests** with links
- **Summary of Code Changes**

## 💡 Tips

**Tip 1**: Use specific Jira filters for targeted analysis
**Tip 2**: Verify GitLab project ID before running
**Tip 3**: Review code changes for release notes

---

**Version**: 1.0  
**Last Updated**: November 2025
