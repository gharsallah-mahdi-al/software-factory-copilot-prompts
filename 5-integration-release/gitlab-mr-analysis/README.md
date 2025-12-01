# GitLab Merge Request Analysis Template

## 📋 Overview

Analyze GitLab merge requests by finding them based on branch criteria and examining code changes comprehensively.

## ✅ Prerequisites

- GitLab MCP Server configured
- Access to GitLab project
- Merge request information (source branch, target branch)

## 🔧 MCP Configuration

### GitLab MCP Server

```json
{
  "mcpServers": {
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

### Required Information

- **Project ID**: `<YOUR_PROJECT_ID>`
- **Source Branch**: `<SOURCE_BRANCH>`
- **Target Branch**: `<TARGET_BRANCH>`

## 🚀 Usage

### Step 1: Find Merge Request

```
Find merge requests in GitLab project <PROJECT_ID> where:
- Source branch is: <SOURCE_BRANCH>
- Target branch is: <TARGET_BRANCH>
```

### Step 2: Examine Diffs

```
For merge request #<MR_ID> in project <PROJECT_ID>,
show me the diffs (code changes)
```

### Step 3: Get Commit Details

```
Provide details for merge commit <COMMIT_SHA> in project <PROJECT_ID>
```

### Step 4: Generate Summary

```
Based on the diffs and commit information, provide:
1. Overview of changes
2. Files modified and significance
3. Total additions/deletions
4. Key functionality changes
5. Potential impacts on codebase
```

## 📤 Output Format

```markdown
# Merge Request Analysis: <MR_TITLE> (#<MR_ID>)

## Overview

[Brief description]

## MR Details

- MR ID, Title, Branches, Author, Date
- Additions/Deletions count

## Files Modified

[List with descriptions]

## Key Functionality Changes

[Detailed explanation]

## Potential Impacts

[Analysis of effects]

## Summary

[Concise wrap-up]
```

## 💡 Tips

**Tip 1**: Use specific branch names for targeted analysis
**Tip 2**: Review file changes for impact assessment
**Tip 3**: Check commit messages for context

---

**Version**: 1.0  
**Last Updated**: November 2025
