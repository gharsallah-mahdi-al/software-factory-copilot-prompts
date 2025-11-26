# Playwright Framework Generation Template

## 📋 Overview

Complete Playwright test automation framework generator using TypeScript. Creates production-ready framework with Page Object Models, test specifications, configuration management, and utilities.

## ✅ Prerequisites

- Node.js (v16+)
- Playwright MCP Server configured
- Access to application under test
- Git repository initialized

## 🔧 MCP Configuration

### Playwright MCP Server

```json
{
  "mcpServers": {
    "playwright": {
      "type": "npx",
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-playwright"]
    }
  }
}
```

## 📝 Customization Guide

### Step 1: Define Your Application

- Application name: `<YOUR_APPLICATION>`
- Application URL: `<YOUR_APPLICATION_URL>`
- Test scenarios to automate

### Step 2: Exploratory Testing

**CRITICAL**: Use Playwright MCP to explore application BEFORE code generation

- Navigate to application
- Take snapshots of each page
- Document selectors (data-test attributes)
- Identify application patterns

### Step 3: Generate Framework

Framework includes:

- Page Object Models (`pages/`)
- Test specifications (`tests/`)
- Configuration files (`config/`)
- Utility functions (`utils/`)
- Test data generators (`utils/test-data.utils.ts`)

### Step 4: Run Tests

```bash
npm install
npx playwright install chromium
npx playwright test --headed
```

## 🚀 Usage

```
Create a Playwright framework for <YOUR_APPLICATION> with the following test scenario:
1. Navigate to login page
2. Login with credentials
3. Navigate to <FEATURE>
4. Perform <ACTION>
5. Verify <EXPECTED_RESULT>
```

## 📤 Output Format

```
project-root/
├── pages/              # Page Object Models
├── tests/              # Test specifications
├── config/             # Configuration files
├── utils/              # Utilities and helpers
├── models/             # TypeScript interfaces
└── fixtures/           # Custom fixtures
```

## 💡 Tips

**Tip 1**: Always create feature branch first
**Tip 2**: Use MCP to explore application before coding
**Tip 3**: Run tests in headed mode initially
**Tip 4**: Document selectors during exploration

## 🔍 Troubleshooting

### Issue: Selector Not Found

**Solution**: Use Playwright MCP to verify selector exists

### Issue: Test Fails

**Solution**: Run in headed mode to see actual behavior

## 📚 Related Templates

- **Test Generation Template**: Simple test generation
- **Jira Test Generation**: Generate tests from Jira stories

---

**Version**: 1.0  
**Last Updated**: November 2025
