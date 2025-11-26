# Jira User Story Test Case Generator - Template

## 📋 Overview

This template helps you generate comprehensive manual E2E test cases from Jira user stories using MCP (Model Context Protocol) server integration. The template provides full requirements coverage, test case generation, and regression suite recommendations based on risk assessment.

## ✅ Prerequisites

- **Jira MCP Server** configured and running
- Access to Jira project with user stories
- Configuration file with Jira project details
- User stories with acceptance criteria defined

## 🔧 MCP Configuration

### Jira MCP Server (Docker-based)

Add to your MCP settings:

```json
{
  "mcpServers": {
    "jira": {
      "type": "docker",
      "image": "mcp/jira:latest",
      "env": {
        "JIRA_URL": "https://your-jira-instance.atlassian.net",
        "JIRA_USER_EMAIL": "your.email@company.com",
        "JIRA_API_TOKEN": "YOUR_JIRA_API_TOKEN"
      }
    }
  }
}
```

### Required Environment Variables

- `JIRA_URL`: Your Jira instance URL
- `JIRA_USER_EMAIL`: Your Jira account email
- `JIRA_API_TOKEN`: Generate from Jira (Account Settings → Security → API tokens)

## 📝 Customization Guide

### Step 1: Create Configuration File

Create `config.json` in your project root:

```json
{
  "jiraProjectName": "<YOUR_PROJECT_NAME>",
  "jiraProjectKey": "<YOUR_PROJECT_KEY>",
  "jiraStories": {
    "keys": ["<PROJECT_KEY>-123", "<PROJECT_KEY>-124"],
    "includeNegatives": false,
    "regressionAnalysis": true,
    "maxTestsPerStory": 15,
    "testTypes": {
      "functional": true,
      "integration": false,
      "security": false,
      "performance": false,
      "accessibility": false,
      "usability": false
    }
  },
  "output": {
    "dir": "./generated-tests",
    "organizationMode": "by-component"
  }
}
```

### Step 2: Customize Configuration Fields

| Field                | Description                             | Example                                  |
| -------------------- | --------------------------------------- | ---------------------------------------- |
| `jiraProjectName`    | Full project name                       | "Customer Portal"                        |
| `jiraProjectKey`     | Project key prefix                      | "CP"                                     |
| `jiraStories.keys`   | Array of story keys to analyze          | ["CP-123", "CP-124"]                     |
| `includeNegatives`   | Generate negative test scenarios        | `false` (default)                        |
| `regressionAnalysis` | Enable regression suite recommendations | `true` (default)                         |
| `maxTestsPerStory`   | Maximum tests per user story            | `15` (default)                           |
| `testTypes`          | Which test types to generate            | See configuration above                  |
| `output.dir`         | Output directory path                   | "./generated-tests"                      |
| `organizationMode`   | How to organize tests                   | "by-component", "by-epic", "by-priority" |

### Step 3: Define Test Strategy

Configure which test types to generate in `config.json`:

- **functional**: Core business functionality tests (default: enabled)
- **integration**: Cross-system integration tests
- **security**: Authentication, authorization, data protection tests
- **performance**: Load, response time, scalability tests
- **accessibility**: WCAG compliance, screen reader tests
- **usability**: User experience, interface validation tests

### Step 4: Set Test Preferences

Adjust test generation behavior:

- **includeNegatives**: Set to `true` to include error handling and invalid input scenarios
- **regressionAnalysis**: Set to `true` to get recommendations for regression suite inclusion
- **maxTestsPerStory**: Limit test cases per story (useful for large stories)
- **organizationMode**: Choose folder structure:
  - `by-component`: Group by system components
  - `by-epic`: Group by epic/feature
  - `by-priority`: Group by priority level

### Step 5: Specify Jira Story Keys

List the Jira user story keys you want to analyze:

```json
{
  "jiraStories": {
    "keys": ["PROJ-1001", "PROJ-1002", "PROJ-1003"]
  }
}
```

Or use JQL to dynamically retrieve stories (advanced):

```json
{
  "jiraStories": {
    "jql": "project = PROJ AND type = Story AND Sprint = 'Sprint 5'",
    "maxResults": 50
  }
}
```

## 🚀 Usage

### Basic Usage

1. **Create configuration file** with your Jira project details
2. **Load this prompt template** in your AI assistant
3. **Run the prompt** with your configuration file path
4. **Review test case matrix** presented by the assistant
5. **Select tests to generate** (all, by priority, by type, custom)
6. **Review generated test cases** in output directory

### Example Invocation

```
I want to generate test cases from Jira user stories using configuration file: config.json
```

### Advanced Usage with Filters

```
Generate test cases from Jira stories in Sprint 5,
including negative tests and security tests,
organized by component.
```

## 📤 Output Format

### Generated Files Structure

```
generated-tests/
├── 2025-11-26-jira-stories/
│   ├── Authentication/
│   │   ├── TC-001-valid-login.md
│   │   └── TC-002-invalid-password.md
│   ├── Payment/
│   │   └── TC-003-checkout-flow.md
│   ├── TEST_SUITE_INDEX.md
│   └── COVERAGE_ANALYSIS.md
```

### Test Case File Format

Each test case includes:

- **YAML frontmatter** with metadata (ID, summary, priority, story links)
- **Test Objective** section
- **User Story Reference** with traceability
- **Business Rules Covered** list
- **Prerequisites** section
- **Test Data Requirements** table
- **Test Steps** with expected results
- **Expected Results** summary
- **Risk Mitigation** notes
- **Traceability** matrix

### Documentation Files

- **TEST_SUITE_INDEX.md**: Complete test inventory with cross-references
- **COVERAGE_ANALYSIS.md**: Requirements coverage matrix and gap analysis
- **Test Matrix**: Interactive selection table with metadata

## 💡 Tips

### Tip 1: Use Specific User Story Keys

For better control, explicitly list story keys rather than using JQL for first-time use.

### Tip 2: Start with Functional Tests Only

Enable only functional tests initially, then add other types as needed:

```json
{
  "testTypes": {
    "functional": true,
    "integration": false,
    "security": false
  }
}
```

### Tip 3: Enable Negative Tests for Critical Features

For high-risk features, enable negative test generation:

```json
{
  "includeNegatives": true
}
```

### Tip 4: Review Acceptance Criteria First

Ensure your Jira user stories have well-defined acceptance criteria before generating tests.

### Tip 5: Use Regression Analysis

Enable regression suite recommendations to identify which tests should run on every build:

```json
{
  "regressionAnalysis": true
}
```

## 🔍 Troubleshooting

### Issue: "Jira MCP Server Not Available"

**Solution:**

- Verify Jira MCP server is configured in MCP settings
- Check that Docker container is running (for Docker-based setup)
- Test Jira connection with a simple query
- Verify JIRA_API_TOKEN is valid and hasn't expired

### Issue: "No User Stories Found"

**Solution:**

- Verify project key is correct (case-sensitive)
- Check that story keys exist in Jira
- Ensure your Jira account has permission to view the stories
- Try accessing stories directly in Jira web interface

### Issue: "Missing Acceptance Criteria"

**Solution:**

- Review flagged stories in Jira
- Add acceptance criteria to stories
- Re-run test generation after updating stories

### Issue: "Too Many Tests Generated"

**Solution:**

- Reduce `maxTestsPerStory` value in configuration
- Disable optional test types (integration, performance, etc.)
- Set `includeNegatives: false` to reduce test count
- Consider splitting large user stories into smaller ones

### Issue: "Test Data Not Defined"

**Solution:**

- Review your user stories for data requirements
- Add explicit test data examples in acceptance criteria
- Update stories with data specifications before generation

## 📚 Related Templates

- **Monthly Activity Report**: Use generated tests in TAF monthly reports
- **Azure DevOps Import**: Import generated tests to Azure DevOps Test Plans
- **GitLab MR Analysis**: Link tests to GitLab merge requests

## 🔗 Additional Resources

- [Jira API Documentation](https://developer.atlassian.com/cloud/jira/platform/rest/v3/)
- [MCP Server Configuration Guide](../../../README.md#jira-mcp-server)
- [Test Case Writing Best Practices](../../../documentation/test-case-best-practices.md)

---

**Version**: 1.0  
**Last Updated**: November 2025  
**Template Source**: Software Factory Prompt Library
