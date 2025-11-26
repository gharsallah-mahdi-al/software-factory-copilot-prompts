# Azure DevOps Test Import Template

## 📋 Overview

Import test cases from markdown files to Azure DevOps Test Plans with proper field mapping and suite organization.

## ✅ Prerequisites

- Azure DevOps MCP Server configured
- Generated test case markdown files
- Azure DevOps Test Plan created
- Configuration file prepared

## 🔧 MCP Configuration

### Azure DevOps MCP Server

```json
{
  "mcpServers": {
    "azure-devops": {
      "type": "npx",
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-azure-devops"],
      "env": {
        "AZURE_DEVOPS_ORG": "<YOUR_ORG>",
        "AZURE_DEVOPS_PAT": "<YOUR_PAT_TOKEN>"
      }
    }
  }
}
```

## 📝 Customization Guide

### Step 1: Create Configuration File

`azure-testplan-config.json`:

```json
{
  "mandatory": {
    "testCaseFolderPath": "generated-tests/<YOUR_PROJECT>/",
    "azureDevOps": {
      "organization": "<YOUR_ORG>",
      "project": "<YOUR_PROJECT>",
      "testPlanId": 0,
      "parentSuiteId": 0
    }
  },
  "optional": {
    "importStructure": "structured",
    "featureSuiteName": "<YOUR_FEATURE>",
    "testConfiguration": "Windows 10"
  }
}
```

### Step 2: Get Azure DevOps IDs

- Test Plan ID: Navigate to Test Plans and copy ID from URL
- Parent Suite ID: Open test suite and copy ID from URL

### Step 3: Run Import

```
Import test cases using configuration file: azure-testplan-config.json
```

## 🚀 Usage

```
Please import test cases using configuration file: azure-testplan-config.json
```

## 📤 Output

- Test Case work items created
- Test suites organized (Positive/Negative/Edge)
- Links to created work items
- Import summary with URLs

## 💡 Tips

**Tip 1**: Verify Test Plan exists before import
**Tip 2**: Use structured import for better organization
**Tip 3**: Review validation summary before confirming

---

**Version**: 1.0  
**Last Updated**: November 2025
