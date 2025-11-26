# Root Cause Analysis (RCA) Tool - README

## 📋 Overview

This Root Cause Analysis (RCA) tool performs comprehensive failure analysis by correlating:

- Test result files (HTML/XML formats)
- Test artifacts (screenshots, error logs, network traces)
- GitLab merge requests and code changes
- JIRA user stories and components

The tool generates a detailed HTML report with evidence-based recommendations for fixing test failures.

---

## ✅ Prerequisites

### Required MCP Servers

- **GitLab MCP**: For retrieving merge requests and diffs
- **JIRA MCP**: For retrieving user stories and assignees

### Required Tools

- File system access (`read_file`, `list_dir`, `grep_search`)
- `runCommands` (for Google Chat notifications)

### Supported Test Result Formats

- **JUnit XML**: Java, Python, JavaScript test frameworks
- **TestNG XML**: Java testing frameworks
- **Playwright JSON/HTML**: Playwright test reports
- **Cypress JSON**: Cypress test reports
- **Custom HTML/XML**: Flexible parsing for other formats

---

## 📁 Directory Structure

Set up your workspace with the following structure:

```
your-project/
├── .env                          # Environment variables (GitLab, JIRA URLs, webhooks)
├── input/
│   ├── rca_config.json          # Configuration file (see below)
│   ├── test-results/            # Test result files directory
│   │   ├── junit-results.xml
│   │   ├── playwright-report.json
│   │   └── test-report.html
│   └── attachments/             # Test artifacts directory
│       ├── screenshots/
│       │   ├── test-login-failed-1.png
│       │   ├── test-checkout-error-2.png
│       │   └── ...
│       ├── logs/
│       │   ├── test-login.log
│       │   ├── network-errors.json
│       │   └── ...
│       └── traces/
│           ├── trace1.zip
│           └── ...
├── templates/                    # HTML report templates
│   ├── root_cause_report_template.html
│   ├── styles/
│   │   └── root_cause.css
│   └── scripts/
│       └── root_cause.js
└── reports/                      # Generated RCA reports (output)
    └── rca_report_{project}_{test_run_id}.html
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

# Team Email (optional)
TAF_TEAM_EMAIL=test-automation@example.com
```

**How to get Google Chat Webhook** (optional):

1. Open Google Chat space → Space name → Apps & Integrations
2. Click "Webhooks" → "Add webhook"
3. Copy the webhook URL

---

### Step 2: Create `rca_config.json`

Create `/input/rca_config.json` with your test run details:

```json
{
  "test_run_id": "20241126-143000",
  "project": "WebApp",
  "test_results_file": "playwright-report.json",
  "test_results_format": "playwright-json",
  "attachments_dir": "test-results/",
  "gitlab_project_ids": "8516,8536,8530",
  "test_automation_project_id": "10853",
  "jira_projects": "AUTH,BILL,PLAT",
  "notification": {
    "google_chat_webhook": "https://chat.googleapis.com/v1/spaces/XXXXXXXXX/messages?key=YOUR_KEY",
    "enabled": false
  }
}
```

---

## 📝 Configuration File Reference

### Field Descriptions

| Field                              | Type    | Required    | Description                                                             | Example                                                                                               |
| ---------------------------------- | ------- | ----------- | ----------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------- |
| `test_run_id`                      | string  | ✅ Yes      | Unique identifier for this test run                                     | `"20241126-143000"` or `"build-12345"`                                                                |
| `project`                          | string  | ✅ Yes      | Project name                                                            | `"WebApp"`, `"MyProject"`                                                                             |
| `test_results_file`                | string  | ✅ Yes      | Path to test results file relative to `/input/test-results/`            | `"junit-results.xml"`, `"playwright-report.json"`                                                     |
| `test_results_format`              | string  | ✅ Yes      | Test result file format                                                 | `"junit-xml"`, `"testng-xml"`, `"playwright-json"`, `"playwright-html"`, `"cypress-json"`, `"custom"` |
| `attachments_dir`                  | string  | ✅ Yes      | Directory containing test artifacts relative to `/input/attachments/`   | `"test-results/"`, `"artifacts/"`                                                                     |
| `gitlab_project_ids`               | string  | ✅ Yes      | Comma-separated GitLab project IDs (application + infrastructure repos) | `"8516,8536,8530"`                                                                                    |
| `test_automation_project_id`       | string  | ✅ Yes      | GitLab project ID for test automation repository                        | `"10853"`                                                                                             |
| `jira_projects`                    | string  | ✅ Yes      | Comma-separated JIRA project keys                                       | `"AUTH,BILL,PLAT"`                                                                                    |
| `notification.google_chat_webhook` | string  | ⚠️ Optional | Google Chat webhook URL for notifications                               | See `.env` file example                                                                               |
| `notification.enabled`             | boolean | ⚠️ Optional | Enable/disable Google Chat notifications                                | `true` or `false`                                                                                     |

---

### Supported Test Result Formats

#### 1. JUnit XML (`junit-xml`)

**File Extension**: `.xml`

**Framework Support**: JUnit (Java), pytest (Python), Jest (JavaScript), Mocha (JavaScript)

**Example Configuration**:

```json
{
  "test_results_file": "junit-results.xml",
  "test_results_format": "junit-xml"
}
```

**Sample File Structure**:

```xml
<testsuite tests="10" failures="3" errors="1" skipped="0">
  <testcase classname="LoginTests" name="testValidLogin" time="2.5">
    <failure message="Expected element not found">
      AssertionError: Element #login-button not found
      at LoginPage.clickLogin (login.spec.js:45:12)
    </failure>
  </testcase>
</testsuite>
```

---

#### 2. TestNG XML (`testng-xml`)

**File Extension**: `.xml`

**Framework Support**: TestNG (Java)

**Example Configuration**:

```json
{
  "test_results_file": "testng-results.xml",
  "test_results_format": "testng-xml"
}
```

**Sample File Structure**:

```xml
<testng-results>
  <suite name="Test Suite">
    <test name="Login Tests">
      <class name="com.example.LoginTest">
        <test-method status="FAIL" name="testLogin">
          <exception class="java.lang.AssertionError">
            <message>Login button not found</message>
          </exception>
        </test-method>
      </class>
    </test>
  </suite>
</testng-results>
```

---

#### 3. Playwright JSON (`playwright-json`)

**File Extension**: `.json`

**Framework Support**: Playwright (JavaScript/TypeScript)

**Example Configuration**:

```json
{
  "test_results_file": "playwright-report.json",
  "test_results_format": "playwright-json"
}
```

**Sample File Structure**:

```json
{
  "suites": [
    {
      "title": "Login Tests",
      "specs": [
        {
          "title": "should login successfully",
          "ok": false,
          "tests": [
            {
              "expectedStatus": "passed",
              "status": "failed",
              "errors": [
                {
                  "message": "Timeout 30000ms exceeded",
                  "stack": "..."
                }
              ],
              "attachments": [
                {
                  "name": "screenshot",
                  "path": "test-results/login-test-failed/screenshot.png"
                }
              ]
            }
          ]
        }
      ]
    }
  ]
}
```

---

#### 4. Playwright HTML (`playwright-html`)

**File Extension**: `.html`

**Framework Support**: Playwright HTML Reporter

**Example Configuration**:

```json
{
  "test_results_file": "playwright-report.html",
  "test_results_format": "playwright-html"
}
```

---

#### 5. Cypress JSON (`cypress-json`)

**File Extension**: `.json`

**Framework Support**: Cypress (JavaScript)

**Example Configuration**:

```json
{
  "test_results_file": "cypress-results.json",
  "test_results_format": "cypress-json"
}
```

---

#### 6. Custom Format (`custom`)

**File Extension**: `.html`, `.xml`, `.json`

**Framework Support**: Any custom test reporting format

**Example Configuration**:

```json
{
  "test_results_file": "custom-report.html",
  "test_results_format": "custom"
}
```

**Note**: For custom formats, the tool will attempt flexible parsing. Ensure your report includes:

- Test names
- Pass/fail status
- Error messages
- Stack traces (optional)
- Timestamps (optional)

---

## 🚀 Usage Instructions

### Step 1: Prepare Test Results

1. Run your test suite and generate a test report
2. Place the test report file in `/input/test-results/`
3. Collect test artifacts (screenshots, logs, traces)
4. Organize artifacts in `/input/attachments/` with subdirectories:
   - `screenshots/` - PNG/JPG images
   - `logs/` - LOG/TXT/JSON files
   - `traces/` - ZIP files or other trace formats

**Example Playwright Command**:

```bash
npx playwright test --reporter=json > /input/test-results/playwright-report.json
```

**Example pytest Command**:

```bash
pytest --junit-xml=/input/test-results/junit-results.xml
```

---

### Step 2: Configure Analysis

1. Create `/input/rca_config.json` with your test run details (see configuration reference above)
2. Verify `.env` file contains correct GitLab and JIRA URLs
3. Ensure GitLab MCP and JIRA MCP are configured and running

---

### Step 3: Run RCA Analysis

Load the prompt and invoke:

```
Perform root cause analysis using configuration file: /input/rca_config.json
```

Or more explicitly:

```
I need to analyze test failures for project WebApp from test run 20241126-143000.
Use the configuration file at /input/rca_config.json to perform comprehensive
root cause analysis with GitLab and JIRA correlation.
```

---

### Step 4: Review Generated Report

The tool will:

1. Parse test results and identify failures
2. Analyze screenshots and error logs
3. Correlate with recent GitLab merge requests
4. Link to JIRA user stories
5. Generate comprehensive HTML report at `/reports/rca_report_{project}_{test_run_id}.html`
6. (Optional) Send Google Chat notification if enabled

**Report Output Location**:

```
/reports/rca_report_WebApp_20241126-143000.html
```

---

## 📊 Report Sections

The generated RCA report includes:

### 1. Executive Summary

- Total failures count
- Confidence score distribution
- Top impacted components
- Analysis scope overview

### 2. Test Run Overview

- Test run metadata (ID, project, date)
- Test statistics (passed, failed, skipped)
- Attachment summary

### 3. Business Context

- GitLab projects analyzed
- JIRA projects analyzed
- Recent changes summary

### 4. Attachment-Based Failure Analysis

- **Visual Error Analysis**: Screenshot analysis, UI errors, layout issues
- **Network Error Analysis**: Failed API endpoints, auth failures, timeouts
- **JavaScript Error Analysis**: Console errors, runtime exceptions
- **Test Data Analysis**: Validation failures, configuration drift

### 5. Dominant Failure Pattern

- Primary root cause (with confidence %)
- Secondary patterns
- Cross-pattern correlation
- Impact amplification

### 6. Timeline of Recent Changes

- Chronological change events
- First failure detection
- Error evolution
- Impact correlation

### 7. Test Categories Affected

- Impact by category with evidence
- Evidence distribution (visual, technical, code, business)

### 8. Detailed Failure Mapping

- Complete table of all failures
- Evidence categories per failure
- Matched merge requests and JIRA stories
- Confidence scores
- Direct links to all evidence

### 9. Evidence-Based Recommendations

- **Immediate Actions** (next 2 hours) with owners
- **Medium-term Actions** (next 24 hours) with ETAs
- **Prevention Strategies** for future occurrences

---

## 🔍 Troubleshooting

### Issue: "No failures detected"

**Solution**:

- Verify test results file path is correct in `rca_config.json`
- Check test results file contains actual test failures
- Ensure test results format matches specified format
- Try opening test results file manually to verify content

---

### Issue: "Cannot parse test results file"

**Solution**:

- Verify `test_results_format` matches actual file format
- Check file is not corrupted or empty
- For custom formats, ensure structure includes test names, status, errors
- Try using `"custom"` format for flexible parsing

---

### Issue: "No attachments found"

**Solution**:

- Verify `attachments_dir` path is correct relative to `/input/attachments/`
- Check attachments exist in specified directories (screenshots/, logs/, traces/)
- Ensure file naming matches test names (e.g., `test-login-failed-1.png` for test "test login failed")
- Review file permissions

---

### Issue: "GitLab MCP not available"

**Solution**:

- Verify GitLab MCP is configured in MCP settings
- Check GitLab personal access token is valid
- Test GitLab connection manually
- Verify `gitlab_project_ids` are correct and accessible

---

### Issue: "JIRA MCP not available"

**Solution**:

- Verify JIRA MCP is configured in MCP settings
- Check JIRA API token is valid and not expired
- Test JIRA connection manually
- Verify `jira_projects` keys are correct

---

### Issue: "Google Chat notification failed"

**Solution**:

- Verify webhook URL is correct (copy from Google Chat)
- Check webhook hasn't been revoked
- Test webhook with curl command manually
- Ensure `notification.enabled` is `true` in config

---

## 💡 Tips for Best Results

### 1. Naming Conventions

Use consistent naming for attachments that match test names:

**Good Examples**:

```
screenshots/
  - test-login-valid-credentials-failed-1.png
  - test-checkout-payment-error-2.png

logs/
  - test-login-valid-credentials.log
  - test-checkout-payment.log
```

**Bad Examples**:

```
screenshots/
  - screenshot1.png  (no test name)
  - error.png        (too generic)
```

---

### 2. Attachment Organization

Organize attachments by type for better analysis:

```
attachments/
├── screenshots/     # Visual failures
├── logs/            # Error logs, console output
├── traces/          # Playwright traces, HAR files
└── network/         # Network request/response logs
```

---

### 3. Test Result Format Selection

Choose the format that best matches your framework:

| Framework  | Recommended Format                     |
| ---------- | -------------------------------------- |
| Playwright | `playwright-json` or `playwright-html` |
| Cypress    | `cypress-json`                         |
| Jest       | `junit-xml`                            |
| Mocha      | `junit-xml`                            |
| pytest     | `junit-xml`                            |
| JUnit      | `junit-xml`                            |
| TestNG     | `testng-xml`                           |
| Other      | `custom`                               |

---

### 4. GitLab Project IDs

Include all relevant GitLab projects:

```json
{
  "gitlab_project_ids": "frontend-repo-id,backend-repo-id,infra-repo-id",
  "test_automation_project_id": "automation-repo-id"
}
```

**How to find GitLab project ID**:

1. Navigate to GitLab project
2. Go to Settings → General
3. Copy "Project ID" from the top of the page

---

### 5. JIRA Project Keys

List all JIRA projects related to your application:

```json
{
  "jira_projects": "AUTH,BILLING,PLATFORM,INFRA"
}
```

**Format**: Use uppercase project keys, comma-separated, no spaces

---

## 🔗 Related Resources

- [GitLab MCP Configuration](../README.md#gitlab-mcp-configuration)
- [JIRA MCP Configuration](../README.md#jira-mcp-configuration)
- [Playwright Documentation](https://playwright.dev/)
- [JUnit XML Format](https://llg.cubic.org/docs/junit/)
- [TestNG Documentation](https://testng.org/)

---

## 📚 Example Configurations

### Example 1: Playwright Project

```json
{
  "test_run_id": "build-12345",
  "project": "E-Commerce-Web",
  "test_results_file": "results.json",
  "test_results_format": "playwright-json",
  "attachments_dir": "test-results/",
  "gitlab_project_ids": "101,102,103",
  "test_automation_project_id": "150",
  "jira_projects": "ECOM,AUTH",
  "notification": {
    "google_chat_webhook": "https://chat.googleapis.com/v1/...",
    "enabled": true
  }
}
```

---

### Example 2: Python pytest Project

```json
{
  "test_run_id": "2024-11-26T14:30:00Z",
  "project": "API-Tests",
  "test_results_file": "junit-report.xml",
  "test_results_format": "junit-xml",
  "attachments_dir": "artifacts/",
  "gitlab_project_ids": "201,202",
  "test_automation_project_id": "250",
  "jira_projects": "API,PLATFORM",
  "notification": {
    "enabled": false
  }
}
```

---

### Example 3: Java TestNG Project

```json
{
  "test_run_id": "regression-suite-2024-11-26",
  "project": "Mobile-App",
  "test_results_file": "testng-results.xml",
  "test_results_format": "testng-xml",
  "attachments_dir": "test-output/",
  "gitlab_project_ids": "301,302,303,304",
  "test_automation_project_id": "350",
  "jira_projects": "MOBILE,AUTH,BILLING",
  "notification": {
    "google_chat_webhook": "https://chat.googleapis.com/v1/...",
    "enabled": true
  }
}
```

---

## 📞 Support

For questions or issues:

- Check [Troubleshooting](#-troubleshooting) section
- Review example configurations
- Verify MCP server configurations
- Contact Test Automation team: `test-automation@example.com`

---

**Version**: 2.0 (Updated for HTML/XML Test Results)  
**Last Updated**: November 2024  
**Maintainer**: Test Automation Factory Team
