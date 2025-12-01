# Generic Application Test Case Generation Template

## 📋 Overview

Generate comprehensive manual test cases for **any application** from requirements (SFD, User Stories, or Azure DevOps work items). This is a generic, customizable template that can be adapted to any software application (ERP, CRM, custom apps, web apps, etc.).

## ⚙️ Before You Start - Customize Placeholders

**IMPORTANT**: This prompt uses placeholders that you must replace with your application-specific values.

Replace these placeholders throughout the prompt:

- `{APPLICATION_NAME}` → Your application name
- `{MODULE_1}`, `{MODULE_2}` → Your application modules
- `{MOD1}`, `{MOD2}` → Module abbreviations
- See the **Placeholder Configuration Guide** section in `prompt.md` for the complete list

## ✅ Prerequisites

- Requirements document (SFD/User Story/Azure DevOps)
- Configuration file
- Application module/component knowledge
- Customized prompt with placeholders replaced

## 🔧 MCP Configuration

Supports multiple input sources:

- **SFD**: Specification documents (text or HTML)
- **User Story**: Markdown files with acceptance criteria
- **Azure DevOps**: Work items via MCP

## 📝 Customization Steps

### Step 1: Customize Placeholders

Open `prompt.md` and replace all placeholders:

1. Find `{APPLICATION_NAME}` → Replace with your app name (e.g., `Salesforce`, `SAP`, `Custom CRM`)
2. Find `{MODULE_1}`, `{MODULE_2}` → Replace with your module names
3. Find `{MOD1}`, `{MOD2}` → Replace with module abbreviations
4. Review the **Placeholder Configuration Guide** section for complete list

### Step 2: Create Configuration File

`test-generation-config.json`:

```json
{
  "inputSource": "sfd",
  "inputDetails": {
    "sfdFile": "sfds/<YOUR_PROJECT>.html"
  },
  "outputFolder": "generated-tests/<YOUR_PROJECT>/",
  "testTypes": {
    "functional": true,
    "integration": false
  },
  "testScenarioTypes": {
    "positive": true,
    "negative": true,
    "edge": true
  }
}
```

### Step 3: Define Your Module Abbreviations

Create a mapping for your application modules:

```
MOD1 = Module Name 1
MOD2 = Module Name 2
MOD3 = Module Name 3
```

## 🚀 Usage

```
Generate test cases using configuration file:
test-generation-config.json
```

## 📤 Output Format

```
generated-tests/<PROJECT>/
└── {YOUR_APP_NAME}/
    └── <Module>/
        ├── Positive/
        ├── Negative/
        └── Edge/
```

## 💡 Tips

**Tip 1**: Replace all placeholders before first use
**Tip 2**: Enable negative tests for critical features
**Tip 3**: Use traceability to link tests to requirements
**Tip 4**: Review test steps for application-specific accuracy
**Tip 5**: Keep D365 examples as reference but adapt to your context

## 🎯 Supported Applications

This template works with **any application type**:

- ✅ ERP systems (SAP, Oracle, D365, NetSuite, etc.)
- ✅ CRM systems (Salesforce, Dynamics CRM, etc.)
- ✅ Custom enterprise applications
- ✅ Web applications
- ✅ Mobile applications
- ✅ Legacy systems

## 📚 Reference

D365 examples are kept throughout the prompt for reference and clarity. Adapt them to your application's terminology and workflows.

---

**Version**: 2.0 (Generic Version)
**Last Updated**: November 2025
**Original**: D365-specific template
**Current**: Generic application template
