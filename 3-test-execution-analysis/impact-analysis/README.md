# Smart Impact Analyzer Agent (SIAA) - README

## 📋 Overview

The Smart Impact Analyzer Agent (SIAA) analyzes release content to predict test maintenance needs and estimate effort **before** deploying a new release.

**Purpose**: Answer the critical question: _"What test maintenance is needed for this release, and how much effort will it take?"_

**Key Capabilities**:

- Analyzes JIRA issues and GitLab code changes for upcoming releases
- Predicts which automated tests need updates
- Identifies specific breaking changes (locators, APIs, logic)
- Estimates maintenance effort in hours per test
- Categorizes updates by complexity (Simple/Moderate/Complex/New)
- Generates sprint planning recommendations
- Professional HTML reports with before/after code examples

---

## 🎯 Use Case

**Scenario**: Your team is preparing Release 3.2 which includes 25 JIRA issues with code changes in GitLab. You have 150 automated tests.

**Questions**:

- Which of our 150 tests will break or need updates?
- How many hours of test maintenance work is required?
- Can we fit this maintenance in the current sprint?
- What are the specific changes needed per test file?

**SIAA provides answers**:

- ✅ **42 tests** require updates
- ✅ **28.5 hours** total effort (3.5 days)
  - 15 simple updates (7.5h)
  - 20 moderate updates (18h)
  - 7 complex updates (3h)
- ✅ **Prioritized list** of test files with exact code changes needed
- ✅ **Sprint allocation** recommendations

---

## ✅ Prerequisites

### Required MCP Servers

- **JIRA MCP**: For retrieving issues, components, assignees
- **GitLab MCP**: For retrieving merge requests, diffs, file changes

### Required Tools

- File system access (`read_file`, `list_dir`, `grep_search`)
- `runCommands` (for Google Chat notifications - optional)

### Required Access

- JIRA project with release/fix versions defined
- GitLab repository with merge requests linked to JIRA keys
- Automated test suite (Playwright, Cypress, Jest, etc.)

---

## 📁 Directory Structure

Set up your workspace with the following structure:

```
your-project/
├── .env                          # Environment variables (GitLab, JIRA URLs)
├── input/
│   └── impact_config.json       # Configuration file (see below)
├── tests/                       # Your automated test suite
│   ├── **/*.spec.ts            # Test specification files
│   ├── page-objects/           # Page objects (if applicable)
│   ├── test-data/              # Test data files
│   └── fixtures/               # Test fixtures
└── reports/                     # Generated impact analysis reports (output)
    └── impact-analysis-{timestamp}.html
```

---

## 🔧 Configuration Guide

### Step 1: Create `.env` File

Create a `.env` file in your project root with the following variables:

```bash
# GitLab Configuration
GITLAB_BASE_URL=https://gitlab.com

# JIRA Configuration
JIRA_BASE_URL=https://jira.example.com

# Google Chat Webhook (optional, for notifications)
GOOGLE_CHAT_WEBHOOK_PROJECT=https://chat.googleapis.com/v1/spaces/XXXXXXXXX/messages?key=YOUR_KEY&token=YOUR_TOKEN
```

---

### Step 2: Create `impact_config.json`

Create `/input/impact_config.json` with your release configuration:

```json
{
  "project": "E-Commerce Platform",
  "fixVersions": ["Release 3.2"],
  "gitlab_project_id": 4003,
  "release_status": "deployed",
  "issuetypes_include": ["Story", "Task", "bug", "Improvement"],
  "status_include": ["Closed", "Done"],
  "confidence_threshold": 50,
  "effort_estimation": {
    "enabled": true,
    "hourly_rates": {
      "simple_update": 0.5,
      "moderate_update": 2,
      "complex_update": 8,
      "new_test_required": 16
    }
  },
  "test_specs": {
    "enabled": true,
    "paths": [
      "tests/**/*.spec.ts",
      "page-objects/**/*.ts",
      "test-data/**/*.json"
    ],
    "framework": "playwright",
    "analysis_depth": "detailed"
  },
  "notification": {
    "enabled": false
  }
}
```

---

## 📝 Configuration File Reference

### Core Fields

| Field                  | Type   | Required    | Description                                                            | Example                        |
| ---------------------- | ------ | ----------- | ---------------------------------------------------------------------- | ------------------------------ |
| `project`              | string | ✅ Yes      | JIRA project name                                                      | `"E-Commerce Platform"`        |
| `fixVersions`          | array  | ✅ Yes      | Release versions to analyze                                            | `["Release 3.2", "Sprint 45"]` |
| `gitlab_project_id`    | number | ✅ Yes      | GitLab project ID                                                      | `4003`                         |
| `release_status`       | string | ✅ Yes      | `"deployed"` (merged to main/master) or `"in_progress"` (merged to rc) | `"deployed"`                   |
| `confidence_threshold` | number | ⚠️ Optional | Minimum confidence % for reporting (default: 50)                       | `50`                           |

---

### JIRA Filters

| Field                | Type  | Required    | Description                  | Example                     |
| -------------------- | ----- | ----------- | ---------------------------- | --------------------------- |
| `issuetypes_include` | array | ✅ Yes      | Issue types to analyze       | `["Story", "Task", "bug"]`  |
| `issuetypes_exclude` | array | ⚠️ Optional | Issue types to exclude       | `["Sub-task", "Epic"]`      |
| `status_include`     | array | ✅ Yes      | Issue statuses to include    | `["Closed", "Done"]`        |
| `status_exclude`     | array | ⚠️ Optional | Issue statuses to exclude    | `["cancelled"]`             |
| `resolution_exclude` | array | ⚠️ Optional | Issue resolutions to exclude | `["Duplicate", "Won't Do"]` |

---

### Effort Estimation Configuration

| Field                                              | Type    | Required    | Description                             | Example |
| -------------------------------------------------- | ------- | ----------- | --------------------------------------- | ------- |
| `effort_estimation.enabled`                        | boolean | ✅ Yes      | Enable effort estimation                | `true`  |
| `effort_estimation.hourly_rates.simple_update`     | number  | ⚠️ Optional | Hours for simple updates (default: 0.5) | `0.5`   |
| `effort_estimation.hourly_rates.moderate_update`   | number  | ⚠️ Optional | Hours for moderate updates (default: 2) | `2`     |
| `effort_estimation.hourly_rates.complex_update`    | number  | ⚠️ Optional | Hours for complex updates (default: 8)  | `8`     |
| `effort_estimation.hourly_rates.new_test_required` | number  | ⚠️ Optional | Hours for new tests (default: 16)       | `16`    |

**Complexity Definitions**:

- **Simple (0.5h)**: Locator changes, minor assertion updates
- **Moderate (2h)**: Logic changes, new test steps, data updates
- **Complex (8h)**: Test redesign, new page objects, dependencies
- **New Test (16h)**: Completely new feature, no existing coverage

---

### Test Specifications Configuration

| Field                       | Type    | Required    | Description                                                  | Example                                           |
| --------------------------- | ------- | ----------- | ------------------------------------------------------------ | ------------------------------------------------- |
| `test_specs.enabled`        | boolean | ✅ Yes      | Enable test specification analysis                           | `true`                                            |
| `test_specs.paths`          | array   | ✅ Yes      | Glob patterns for test files                                 | `["tests/**/*.spec.ts", "**/*.test.js"]`          |
| `test_specs.framework`      | string  | ✅ Yes      | Test framework                                               | `"playwright"`, `"cypress"`, `"jest"`, `"testng"` |
| `test_specs.analysis_depth` | string  | ⚠️ Optional | `"detailed"` (read test code) or `"basic"` (file names only) | `"detailed"`                                      |

---

## 🚀 Usage Instructions

### Step 1: Identify Your Release

1. Ensure JIRA release/fix version is defined (e.g., "Release 3.2")
2. Ensure all issues for the release have the correct fix version set
3. Ensure GitLab merge requests are merged and branch names contain JIRA keys

**Example Branch Naming**:

```
✅ PROJ-1234_add-login-feature (correct)
❌ feature/login (missing JIRA key)
```

---

### Step 2: Configure Analysis

1. Create `/input/impact_config.json` with your release details
2. Set `fixVersions` to your target release
3. Set `gitlab_project_id` to your repository
4. Configure `test_specs.paths` to point to your test files
5. Adjust effort rates if needed (or use defaults)

---

### Step 3: Run Analysis

Load the prompt and invoke:

```
Analyze test maintenance needs for Release 3.2 using configuration: /input/impact_config.json
```

The tool will:

1. ✅ Retrieve all JIRA issues for Release 3.2
2. ✅ Find correlated GitLab merge requests
3. ✅ Analyze code changes (files, diffs, change types)
4. ✅ Read your test specification files
5. ✅ Predict which tests are affected by each code change
6. ✅ Identify specific breaking changes (locators, APIs, etc.)
7. ✅ Estimate effort for each test update
8. ✅ Generate HTML report with prioritized action plan

---

### Step 4: Review Report

The HTML report (`/reports/impact-analysis-{timestamp}.html`) contains:

**1. Executive Summary**

- Total issues analyzed
- Total tests requiring updates
- Total effort estimation (hours/days)
- Average confidence score

**2. Effort Breakdown Table**

```
Complexity         | Test Count | Hours/Test | Total Hours | %
-------------------|------------|------------|-------------|----
Simple Updates     | 15         | 0.5h       | 7.5h        | 26%
Moderate Updates   | 20         | 2h         | 40h         | 69%
Complex Updates    | 2          | 8h         | 16h         | 5%
New Tests Required | 0          | 16h        | 0h          | 0%
-------------------|------------|------------|-------------|----
TOTAL              | 37         | -          | 63.5h       | 100%
```

**3. Sprint Planning Recommendation**

- Total capacity needed: 63.5 hours (7.9 days)
- Sprint allocation suggestions
- Priority-based timeline

**4. High/Medium/Low Confidence Predictions**
Each section shows:

- JIRA issue details
- Related merge requests
- Code changes summary
- **Affected test files** with:
  - Test file path
  - Priority badge (HIGH/MEDIUM/LOW)
  - Effort estimation (hours)
  - **Specific breaking change** identified
  - **Required update** with before/after code
  - Complexity level
  - Dependencies

**5. Complete Analysis Summary Table**
All issues with:

- JIRA key and summary
- Component
- MR count
- Tests impacted
- **Total effort (hours)**
- Confidence %
- Priority

**6. Test Maintenance Action Plan**
Prioritized by HIGH/MEDIUM/LOW with:

- Test file paths
- Related JIRA issues
- Breaking change descriptions
- Required code updates (before/after)
- Acceptance criteria
- Grouped by sprint recommendations

---

## 📊 Example Report Output

### Executive Summary

```
📊 Release 3.2 Impact Analysis
- 25 Issues Analyzed
- 37 Tests Requiring Updates
- 63.5 Hours Estimated Effort
- 87% Average Confidence
```

### Sample Test Maintenance Item

```
🔧 HIGH PRIORITY

Test File: tests/login.spec.ts
Related JIRA: PROJ-1234 - Add 2FA to login flow
Component: Authentication
Effort: 2h (Moderate Update)
Confidence: 95%

Breaking Change:
- Button ID changed from 'login-btn' to 'submit-login'
- New 2FA input field added

Required Update:
// ❌ Current (will break)
await page.locator('#login-btn').click();

// ✅ Updated (required)
await page.locator('#submit-login').click();
await page.locator('#two-factor-code').fill('123456');
await page.locator('#verify-2fa-btn').click();

Acceptance Criteria:
✓ Update button locator
✓ Add 2FA input step
✓ Add 2FA verification step
✓ Update test data with 2FA codes
```

---

## 🔍 Troubleshooting

### Issue: "No JIRA issues found"

**Solution**:

- Verify `project` name matches JIRA project exactly
- Check `fixVersions` contains correct version names (case-sensitive)
- Ensure issues have the fix version assigned
- Review JIRA filter criteria (issuetypes, status)

---

### Issue: "No GitLab merge requests found"

**Solution**:

- Verify `gitlab_project_id` is correct
- Ensure merge requests have branch names containing JIRA keys
- Check `release_status`:
  - `"deployed"`: Looks for MRs merged to `major`/`minor` branches
  - `"in_progress"`: Looks for MRs merged to `rc` branch with `_rc` suffix

---

### Issue: "No test files found"

**Solution**:

- Verify `test_specs.paths` glob patterns are correct
- Check paths are relative to workspace root
- Ensure test files exist at specified locations
- Try broader patterns: `"**/*.spec.ts"` or `"**/*.test.js"`

---

### Issue: "Low confidence scores / No specific predictions"

**Possible causes**:

- Test files don't follow naming conventions matching components
- Test file code doesn't reference changed code directly
- `analysis_depth` set to `"basic"` (change to `"detailed"`)

**Solutions**:

- Use `analysis_depth: "detailed"` to read actual test code
- Ensure test files are accessible and readable
- Review component naming alignment between JIRA and code

---

### Issue: "Effort estimates seem incorrect"

**Solution**:

- Adjust hourly rates in `effort_estimation.hourly_rates`
- Review complexity categorization logic
- Provide feedback to improve AI predictions

---

## 💡 Tips for Best Results

### 1. Naming Conventions

**JIRA Components should match code structure**:

```
JIRA Component: "Login"
GitLab Path: src/components/Login.tsx
Test Path: tests/login.spec.ts
```

**Branch naming must include JIRA keys**:

```
✅ PROJ-1234_feature-name
✅ PROJ-1234_rc (for release candidates)
❌ feature/my-feature (no JIRA key)
```

---

### 2. Use Detailed Analysis

Always use `"analysis_depth": "detailed"` for best predictions:

- Reads actual test code
- Identifies specific locators/selectors
- Detects API calls and mocking
- Provides exact code changes needed

---

### 3. Run Analysis Early

Best timing:

- **Week 1 of sprint**: After JIRA planning, before coding
- **Mid-sprint**: After code reviews, before QA
- **Pre-release**: Final check before deployment

This gives time to plan test maintenance capacity.

---

### 4. Iterate on Effort Rates

Start with defaults, then adjust based on your team:

```json
{
  "hourly_rates": {
    "simple_update": 0.5, // Adjust based on your team speed
    "moderate_update": 2, // Include code review time
    "complex_update": 8, // Include debugging time
    "new_test_required": 16 // Include research time
  }
}
```

---

### 5. Component Mapping

Ensure JIRA components are properly set:

- Every issue should have a component
- Components should map to code directories
- Use consistent component naming

---

## 📚 Example Configurations

### Example 1: Playwright E2E Tests

```json
{
  "project": "E-Commerce Web",
  "fixVersions": ["Release 2.5"],
  "gitlab_project_id": 101,
  "release_status": "deployed",
  "issuetypes_include": ["Story", "Task", "bug"],
  "status_include": ["Closed", "Done"],
  "confidence_threshold": 50,
  "effort_estimation": {
    "enabled": true,
    "hourly_rates": {
      "simple_update": 0.5,
      "moderate_update": 2,
      "complex_update": 8,
      "new_test_required": 16
    }
  },
  "test_specs": {
    "enabled": true,
    "paths": [
      "tests/**/*.spec.ts",
      "page-objects/**/*.ts",
      "test-data/**/*.json"
    ],
    "framework": "playwright",
    "analysis_depth": "detailed"
  },
  "notification": {
    "enabled": false
  }
}
```

---

### Example 2: Java TestNG API Tests

```json
{
  "project": "Banking API",
  "fixVersions": ["v3.1.0"],
  "gitlab_project_id": 250,
  "release_status": "deployed",
  "issuetypes_include": ["Story", "bug", "Improvement"],
  "status_include": ["Closed"],
  "effort_estimation": {
    "enabled": true,
    "hourly_rates": {
      "simple_update": 1,
      "moderate_update": 3,
      "complex_update": 12,
      "new_test_required": 24
    }
  },
  "test_specs": {
    "enabled": true,
    "paths": ["src/test/java/**/*Test.java", "src/test/resources/**/*.json"],
    "framework": "testng",
    "analysis_depth": "detailed"
  },
  "notification": {
    "google_chat_webhook": "https://chat.googleapis.com/v1/...",
    "enabled": true
  }
}
```

---

### Example 3: Cypress Component Tests

```json
{
  "project": "Customer Portal",
  "fixVersions": ["Sprint 24"],
  "gitlab_project_id": 350,
  "release_status": "in_progress",
  "issuetypes_include": ["Story", "Task"],
  "status_include": ["In Progress", "Code Review", "Done"],
  "effort_estimation": {
    "enabled": true
  },
  "test_specs": {
    "enabled": true,
    "paths": [
      "cypress/e2e/**/*.cy.js",
      "cypress/component/**/*.cy.js",
      "cypress/support/**/*.js"
    ],
    "framework": "cypress",
    "analysis_depth": "detailed"
  },
  "notification": {
    "enabled": false
  }
}
```

---

## 🎯 Confidence Scoring Methodology

The confidence score (0-100%) indicates prediction accuracy:

### Scoring Factors

| Factor                  | Weight | Description                                      |
| ----------------------- | ------ | ------------------------------------------------ |
| **Direct File Match**   | 40%    | Test files directly reference changed code files |
| **Component Mapping**   | 30%    | JIRA components align with changed GitLab paths  |
| **Code Analysis Depth** | 20%    | Actual test code examined vs changed code        |
| **Naming Conventions**  | 10%    | Consistent naming between tests and components   |

### Confidence Levels

- **High (≥80%)**: Test code analyzed, specific breaking changes identified, exact fix provided
- **Medium (50-79%)**: Test file found, probable impact predicted, general recommendations
- **Low (<50%)**: Indirect correlation, exploratory testing recommended

---

## 📞 Support

For questions or issues:

- Check [Troubleshooting](#-troubleshooting) section
- Review example configurations
- Verify MCP server configurations
- Contact Test Automation team

---

**Version**: 2.0 (Predictive Test Maintenance Analysis)  
**Last Updated**: November 2024  
**Maintainer**: Test Automation Factory Team
