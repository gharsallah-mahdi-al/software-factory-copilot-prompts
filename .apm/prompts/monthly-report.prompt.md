---
description: Generate monthly activity reports from project data
version: "1.0.0"
author: Software Factory Team
input:
  - project_name
  - report_period
  - data_sources
mcp:
  - jira
---

# Monthly Team Activity Report

_Version: <period>_

Generate a comprehensive activity report of all completed Test Automation Factory (TAF) tasks for the period: **<period>**.

## Data Parameters & Source

- Project: `<YOUR_PROJECT_NAME>`
- Period: `<REPORTING_PERIOD>` (e.g., "June 2025", "Q2 2025")
- Status: Completed tasks (Done, "DATA : MEP DONE", "DATA : CLOSED")
- Data source: [Specify: Jira, database, CSV export, etc.]
- Data collection: [Manual/Automated]. If automated, describe the script or integration.

## Table of Contents

1. Executive Summary
2. Completed Work By Category
3. Detailed Task Breakdown
4. Key Achievements
5. Risks & Blockers
6. Lessons Learned / Continuous Improvement
7. Upcoming Focus
8. Google Chat Distribution
9. Validation Checklist

---

## Report Structure

### Executive Summary

Provide a high-level overview of the Test Automation Factory's accomplishments during **<period>**. Example:

- Total tasks completed: <count>
- Breakdown by priority: <Highest: X, High: Y, Medium: Z, Minor: W>
- Key metrics:
  - Test execution success rate: <percentage>
  - Automation coverage increase: <percentage>
  - Number of fixed flaky tests: <count>

_Example:_

> In <period>, the TAF team completed 42 tasks, with the majority (20) being high-priority. Test execution success rate improved to 98%, automation coverage increased by 7%, and 5 flaky tests were stabilized.

### Completed Work By Category

#### 1. Framework & Infrastructure Improvements

- <List all completed tasks related to test framework enhancements, infrastructure upgrades, or tooling improvements>

#### 2. Test Development & Maintenance

- <List all completed tasks related to new test creation, test maintenance, or test refactoring>

#### 3. Bug Fixes

- <List all completed tasks related to fixing issues in the test suite>

#### 4. Integration & Configuration

- <List all completed tasks related to system integrations or configuration management>

#### 5. Training & Documentation

- <List all completed tasks related to training, documentation, or knowledge sharing>

### Detailed Task Breakdown

For each completed task, use the following format:

#### `<PROJECT_KEY>`-<NUMBER>: <Task Summary>

**Status**: <Status>  
**Priority**: <Priority>  
**Assignee**: <Name>  
**Completed Date**: <Date>  
**Description**:
<Brief description of the work done, including its purpose and impact>

_Example:_

#### TAF-1234: Upgrade Playwright to v1.45

**Status**: Done  
**Priority**: High  
**Assignee**: Jane Doe  
**Completed Date**: 2025-06-15  
**Description**: Upgraded Playwright to the latest version to leverage new features and improve test stability.

### Key Achievements

- <Highlight 1>
- <Highlight 2>
- <Highlight 3>

_Example:_

- Reduced test flakiness by 80%
- Achieved 95% automation coverage for CRM module
- Onboarded 2 new team members

### Risks & Blockers

- <Risk or blocker 1>
- <Risk or blocker 2>

_Example:_

- Delayed API migration impacting test coverage
- Resource constraints for mobile automation

### Lessons Learned / Continuous Improvement

- <Lesson or improvement 1>
- <Lesson or improvement 2>

_Example:_

- Early stakeholder feedback reduced rework
- Automated flaky test detection improved stability

### Upcoming Focus

Based on the completed work, suggest focus areas for next month:

- <Focus area 1>
- <Focus area 2>
- <Focus area 3>

_Example:_

- Expand automation to ERP modules
- Address remaining flaky tests
- Improve reporting dashboard

## Google Chat Distribution

To share this report in Google Chat, use the following HTML-formatted card. You can automate this step using a webhook or bot integration. Ensure all placeholders are filled and special characters are escaped for JSON.

**Google Space URL:** `<YOUR_GOOGLE_CHAT_WEBHOOK_URL>`

**Before sending the report:**

Ask the user:

> Do you want to send the report to the default Google Space, or specify another webhook URL?

- If default, use the configured webhook URL
- If custom, prompt for the new URL and use it in the curl command below.

**Example curl command:**

```bash
curl -X POST "${GOOGLE_SPACE_URL}" \
  -H "Content-Type: application/json" \
  -d @taf-activity-report-<period>.json
```

Replace `<GOOGLE_SPACE_URL>` with your Google Chat webhook URL and `<period>` with the reporting period. Save the JSON card below as `taf-activity-report-<period>.json` before posting.

```json
{
  "cards": [
    {
      "header": {
        "title": "TAF Activity Report: <period>",
        "subtitle": "Test Automation Factory"
      },
      "sections": [
        {
          "header": "Executive Summary",
          "widgets": [
            {
              "textParagraph": {
                "text": "<Insert executive summary here>"
              }
            }
          ]
        },
        {
          "header": "Framework & Infrastructure Improvements (<count> tasks)",
          "widgets": [
            {
              "textParagraph": {
                "text": "<Bullet list of key tasks with <br> separating each item>"
              }
            }
          ]
        },
        {
          "header": "Test Development & Maintenance (<count> tasks)",
          "widgets": [
            {
              "textParagraph": {
                "text": "<Bullet list of key tasks with <br> separating each item>"
              }
            }
          ]
        },
        {
          "header": "Bug Fixes (<count> tasks)",
          "widgets": [
            {
              "textParagraph": {
                "text": "<Bullet list of key tasks with <br> separating each item>"
              }
            }
          ]
        },
        {
          "header": "Integration & Configuration (<count> tasks)",
          "widgets": [
            {
              "textParagraph": {
                "text": "<Bullet list of key tasks with <br> separating each item>"
              }
            }
          ]
        },
        {
          "header": "Training & Documentation (<count> tasks)",
          "widgets": [
            {
              "textParagraph": {
                "text": "<Bullet list of key tasks with <br> separating each item>"
              }
            }
          ]
        },
        {
          "header": "Detailed Task Highlights",
          "widgets": [
            {
              "textParagraph": {
                "text": "<b><PROJECT_KEY>-<NUMBER>: <Task Summary></b><br>Status: <Status><br>Priority: <Priority><br>Assignee: <Name><br>Completed Date: <Date><br>Description: <Brief description>"
              }
            }
          ]
        },
        {
          "header": "Key Achievements",
          "widgets": [
            {
              "textParagraph": {
                "text": "<Bullet list of key achievements with <br> separating each item>"
              }
            }
          ]
        },
        {
          "header": "Upcoming Focus",
          "widgets": [
            {
              "textParagraph": {
                "text": "<Bullet list of focus areas with <br> separating each item>"
              }
            }
          ]
        }
      ]
    }
  ]
}
```

---

## Validation Checklist

- [ ] All placeholders replaced with actual data
- [ ] Data source and collection method documented
- [ ] All sections completed (including Risks, Lessons Learned)
- [ ] Google Chat card tested for formatting
- [ ] Report reviewed by a peer
