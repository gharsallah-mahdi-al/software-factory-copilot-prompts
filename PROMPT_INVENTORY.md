# Prompt Inventory# Prompt Inventory# Software Factory Prompts Inventory# Prompt Inventory# Prompt Inventory# Software Factory Prompt Inventory



Complete catalog of all 13 prompt templates organized by workflow category.Complete catalog of all 13 prompt templates organized by workflow category.Complete catalog of all available prompt templates organized by workflow category.| Category | Prompt Name | Description | MCP | Config |



**Last Updated**: December 2024  **Last Updated**: December 2024 ## 📊 Prompt Summary|----------|-------------|-------------|-----|--------|

**Total Prompts**: 13  

**Categories**: 6**Total Prompts**: 13



---**Categories**: 6| # | Category | Prompt Name | Location | Purpose | MCP Required || 1. Test Generation | Manual Test Cases | Generate test cases from FSD/specs | ❌ | ❌ |A complete inventory of all prompts available in this project.> **Last Updated**: November 2024



## Required MCP Servers by Template---|---|----------|-------------|----------|---------|:------------:|



| Template                    | Required MCP Server(s) |## All Prompts Summary| 1 | Test Generation | Manual Test Cases | `1-test-generation/manual-test-cases/` | Generate comprehensive test cases from requirements specs and FSD documents | ❌ || 1. Test Generation | User Stories | Generate user stories with acceptance criteria | ❌ | ❌ |

| --------------------------- | ---------------------- |

| Jira Test Generation        | Jira MCP               || # | Category | Prompt Name | Location | MCP Required || 2 | Test Generation | User Stories | `1-test-generation/user-stories/` | Create detailed user stories with acceptance criteria and test scenarios | ❌ |

| Jira-GitLab Analysis        | Jira MCP, GitLab MCP   |

| GitLab MR Analysis          | GitLab MCP             ||---|----------|-------------|----------|:------------:|

| Playwright Framework        | Playwright MCP         |

| Azure DevOps Import         | Azure DevOps MCP       || 1 | Test Generation | Manual Test Cases | `1-test-generation/manual-test-cases/` | No || 3 | Test Generation | Jira Test Generation | `1-test-generation/from-jira-stories/` | Generate test cases directly from Jira user stories | ✅ Jira || 1. Test Generation | From Jira Stories | Generate tests from Jira stories | ✅ Jira | ❌ |> **Total Prompts**: 12

| RCA Analysis                | GitLab MCP             |

| Impact Analysis             | Jira MCP, GitLab MCP   || 2 | Test Generation | User Stories | `1-test-generation/user-stories/` | No |

| Monthly Activity Report     | Jira MCP (optional)    |

| 3 | Test Generation | Jira Test Generation | `1-test-generation/from-jira-stories/` | Yes - Jira || 4 | Test Generation | Playwright Tests | `1-test-generation/playwright-tests/` | Quick Playwright test templates for common scenarios | ❌ |

---

| 4 | Test Generation | Playwright Tests | `1-test-generation/playwright-tests/` | No |

## All Templates by Category

| 5 | Test Automation | Playwright Framework | `2-test-automation/playwright-framework/` | No || 5 | Test Automation | Playwright Framework | `2-test-automation/playwright-framework/` | Generate complete Playwright test automation framework structure | ❌ || 1. Test Generation | Playwright Tests | Generate Playwright test templates | ❌ | ❌ |

### 1. Test Generation

| 6 | Test Automation | Code Review | `2-test-automation/playwright-code-review/` | No |

| Template                 | Location                                | MCP Required | Purpose                                      |

| ------------------------ | --------------------------------------- | ------------ | -------------------------------------------- || 7 | Execution & Analysis | RCA Test Failures | `3-test-execution-analysis/rca-test-failures/` | Yes - GitLab || 6 | Test Automation | Code Review | `2-test-automation/playwright-code-review/` | Review Playwright test code for quality, best practices, and optimization | ❌ |

| Manual Test Cases        | `1-test-generation/manual-test-cases/`  | No           | Generate test cases from requirements        |

| User Stories             | `1-test-generation/user-stories/`       | No           | Create user stories with acceptance criteria || 8 | Execution & Analysis | Impact Analysis | `3-test-execution-analysis/impact-analysis/` | Yes - Jira, GitLab |

| Jira Test Generation     | `1-test-generation/from-jira-stories/`  | Jira         | Generate tests from Jira user stories        |

| Playwright Tests         | `1-test-generation/playwright-tests/`   | No           | Quick Playwright test templates              || 9 | Code Quality | Code Review | `4-code-quality/code-review/` | No || 7 | Execution & Analysis | RCA Test Failures | `3-test-execution-analysis/rca-test-failures/` | Perform root cause analysis on test failures from HTML/XML test results | ✅ GitLab || 2. Test Automation | Playwright Framework | Generate complete Playwright framework | ❌ | ❌ || Category | Prompt Name | Short Description | MCP Required | Config File |



### 2. Test Automation| 10 | Integration & Release | GitLab MR Analysis | `5-integration-release/gitlab-mr-analysis/` | Yes - GitLab |



| Template                 | Location                                    | MCP Required | Purpose                                 || 11 | Integration & Release | Jira-GitLab Analysis | `5-integration-release/jira-gitlab-release-analysis/` | Yes - Jira, GitLab || 8 | Execution & Analysis | Impact Analysis | `3-test-execution-analysis/impact-analysis/` | Predict which tests will be affected by code changes and estimate maintenance effort | ✅ Jira, GitLab |

| ------------------------ | ------------------------------------------- | ------------ | --------------------------------------- |

| Playwright Framework     | `2-test-automation/playwright-framework/`   | Playwright   | Generate complete Playwright framework  || 12 | Integration & Release | Azure DevOps Import | `5-integration-release/azure-devops-test-import/` | Yes - Azure DevOps |

| Playwright Code Review   | `2-test-automation/playwright-code-review/` | No           | Review Playwright test code quality     |

| 13 | Reporting | Monthly Report | `6-reporting-dashboards/monthly-activity-report/` | Optional - Jira || 9 | Code Quality | Code Review | `4-code-quality/code-review/` | Advanced code review for production code with severity-based prioritization | ❌ || 2. Test Automation | Playwright Code Review | Review Playwright test code | ❌ | ❌ |

### 3. Test Execution & Analysis

---| 10 | Integration & Release | GitLab MR Analysis | `5-integration-release/gitlab-mr-analysis/` | Analyze GitLab merge requests, review changes, and provide recommendations | ✅ GitLab |

| Template             | Location                                       | MCP Required | Purpose                               |

| -------------------- | ---------------------------------------------- | ------------ | ------------------------------------- |## By Category| 11 | Integration & Release | Jira-GitLab Analysis | `5-integration-release/jira-gitlab-release-analysis/` | Coordinate Jira issues with GitLab merge requests for release planning | ✅ Jira, GitLab || 3. Test Execution & Analysis | RCA Test Failures | Root cause analysis of test failures | ❌ | ✅ ||----------|-------------|-------------------|--------------|-------------|## 📚 Table of Contents

| RCA Test Failures    | `3-test-execution-analysis/rca-test-failures/` | GitLab       | Root cause analysis of test failures  |

| Impact Analysis      | `3-test-execution-analysis/impact-analysis/`   | Jira, GitLab | Predict test impact from code changes |### 1. Test Generation (4 prompts)| 12 | Integration & Release | Azure DevOps Import | `5-integration-release/azure-devops-test-import/` | Import test cases from markdown to Azure DevOps Test Plans | ✅ Azure DevOps |



### 4. Code Quality| Prompt | Path | MCP | Purpose || 13 | Reporting | Monthly Report | `6-reporting-dashboards/monthly-activity-report/` | Generate monthly activity reports with test metrics and team performance data | ✅ Jira (optional) || 3. Test Execution & Analysis | Impact Analysis | Predict test impact from code changes | ✅ Jira, GitLab | ✅ |



| Template     | Location                      | MCP Required | Purpose                        ||--------|------|:---:|---------|

| ------------ | ----------------------------- | ------------ | ------------------------------ |

| Code Review  | `4-code-quality/code-review/` | No           | Review production code quality || Manual Test Cases | `1-test-generation/manual-test-cases/` | No | Generate test cases from requirements and FSD docs |---| 4. Code Quality | Code Review | Review code for quality and best practices | ❌ | ❌ || 1. Test Generation | Manual Test Cases | Generate comprehensive test cases from FSD/specification documents | ❌ No | ❌ No |



### 5. Integration & Release| User Stories | `1-test-generation/user-stories/` | No | Create user stories with acceptance criteria |



| Template              | Location                                              | MCP Required | Purpose                         || Jira Test Generation | `1-test-generation/from-jira-stories/` | Jira | Generate tests from Jira user stories |## 📁 Category Details| 5. Integration & Release | GitLab MR Analysis | Analyze GitLab merge requests | ✅ GitLab | ❌ |

| --------------------- | ----------------------------------------------------- | ------------ | ------------------------------- |

| GitLab MR Analysis    | `5-integration-release/gitlab-mr-analysis/`           | GitLab       | Analyze GitLab merge requests   || Playwright Tests | `1-test-generation/playwright-tests/` | No | Quick Playwright test templates |

| Jira-GitLab Analysis  | `5-integration-release/jira-gitlab-release-analysis/` | Jira, GitLab | Coordinate Jira-GitLab releases |

| Azure DevOps Import   | `5-integration-release/azure-devops-test-import/`     | Azure DevOps | Import tests to Azure DevOps    |### 1️⃣ Test Generation (`1-test-generation/`)| 5. Integration & Release | Jira-GitLab Release Analysis | Coordinate Jira and GitLab releases | ✅ Jira, GitLab | ❌ || 1. Test Generation | User Stories | Generate formatted user stories with acceptance criteria from specifications | ❌ No | ❌ No |- [Testing & Test Generation](#testing--test-generation)



### 6. Reporting & Dashboards### 2. Test Automation (2 prompts)



| Template       | Location                                          | MCP Required    | Purpose                           |Prompts for creating and generating test cases, user stories, and test templates.| 5. Integration & Release | Azure DevOps Test Import | Import tests to Azure DevOps | ✅ Azure DevOps | ✅ |

| -------------- | ------------------------------------------------- | --------------- | --------------------------------- |

| Monthly Report | `6-reporting-dashboards/monthly-activity-report/` | Jira (optional) | Generate monthly activity reports || Prompt | Path | MCP | Purpose |



---|--------|------|:---:|---------|| Prompt | Files | MCP | Skills Required || 6. Reporting & Dashboards | Monthly Activity Report | Generate monthly activity reports | ❌ | ❌ || 1. Test Generation | From Jira Stories | Generate test cases directly from Jira stories and requirements | ✅ Yes (Jira) | ❌ No |- [Integration & Release Management](#integration--release-management)



## Getting Started| Playwright Framework | `2-test-automation/playwright-framework/` | No | Generate complete Playwright framework |



1. Browse the tables above to find a template that matches your workflow| Code Review | `2-test-automation/playwright-code-review/` | No | Review Playwright test code quality ||--------|-------|-----|-----------------|

2. Navigate to the template's folder using the location path

3. Read the `README.md` for setup instructions and MCP configuration### 3. Test Execution & Analysis (2 prompts)| **Manual Test Cases** | `prompt.md`, `README.md` | ❌ | Requirements analysis, test design |## Summary| 1. Test Generation | Playwright Tests | Generate Playwright test templates from specifications | ❌ No | ❌ No |- [Automation Frameworks](#automation-frameworks)

4. Copy `prompt.md` into Copilot Chat

5. Customize placeholders for your project| Prompt | Path | MCP | Purpose || **User Stories** | `prompt.md`, `README.md` | ❌ | Product knowledge, BDD terminology |

6. Execute and iterate

|--------|------|:---:|---------|

For MCP configuration details, see the [main README](./README.md#mcp-configuration-guide).

| RCA Test Failures | `3-test-execution-analysis/rca-test-failures/` | GitLab | Root cause analysis of test failures || **Jira Test Generation** | `prompt.md`, `README.md` | Jira | Jira API, test case design |- **Total Prompts**: 13| 2. Test Automation | Playwright Framework | Generate complete Playwright test framework with scaffolding | ❌ No | ❌ No |- [Code Quality & Review](#code-quality--review)

---

| Impact Analysis | `3-test-execution-analysis/impact-analysis/` | Jira, GitLab | Predict test impact from code changes |

**Version**: 1.0  

**Maintainer**: Software Factory Team| **Playwright Tests** | `prompt.md`, `README.md` | ❌ | Playwright basics, Selectors |


### 4. Code Quality (1 prompt)

- **Require MCP**: 6

| Prompt | Path | MCP | Purpose |

|--------|------|:---:|---------|### 2️⃣ Test Automation (`2-test-automation/`)

| Code Review | `4-code-quality/code-review/` | No | Review production code quality |

- **Require Config**: 3| 2. Test Automation | Playwright Code Review | Review Playwright test code for quality and best practices | ❌ No | ❌ No |- [Analysis & Diagnostics](#analysis--diagnostics)

### 5. Integration & Release (3 prompts)

Prompts for building and reviewing test automation frameworks.

| Prompt | Path | MCP | Purpose |

|--------|------|:---:|---------|| 3. Test Execution & Analysis | RCA Test Failures | Perform root cause analysis on test failures from logs | ❌ No | ❌ No |- [Reporting](#reporting)

| GitLab MR Analysis | `5-integration-release/gitlab-mr-analysis/` | GitLab | Analyze GitLab merge requests |

| Jira-GitLab Analysis | `5-integration-release/jira-gitlab-release-analysis/` | Jira, GitLab | Coordinate Jira and GitLab releases || Prompt | Files | MCP | Skills Required |

| Azure DevOps Import | `5-integration-release/azure-devops-test-import/` | Azure DevOps | Import tests to Azure DevOps |

|--------|-------|-----|-----------------|| 3. Test Execution & Analysis | Impact Analysis | Predict which tests will be affected by code changes | ✅ Yes (Jira, GitLab) | ✅ Yes |- [Quick Reference Table](#quick-reference-table)

### 6. Reporting & Dashboards (1 prompt)

| **Playwright Framework** | `prompt.md`, `README.md` | ❌ | TypeScript, Playwright, Page Object Model |

| Prompt | Path | MCP | Purpose |

|--------|------|:---:|---------|| **Playwright Code Review** | `prompt.md`, `README.md` | ❌ | TypeScript, Playwright best practices || 4. Code Quality | Code Review | Review code for quality, best practices and improvements | ❌ No | ❌ No |

| Monthly Report | `6-reporting-dashboards/monthly-activity-report/` | Jira (optional) | Generate monthly activity reports |

### 3️⃣ Test Execution & Analysis (`3-test-execution-analysis/`)| 5. Integration & Release | GitLab MR Analysis | Analyze GitLab merge requests for context and quality | ✅ Yes (GitLab) | ❌ No |---

---

Prompts for analyzing test failures and predicting impact of changes.| 5. Integration & Release | Jira-GitLab Release Analysis | Coordinate and analyze Jira and GitLab releases together | ✅ Yes (Jira, GitLab) | ❌ No |

## MCP Requirements

| Prompt | Files | MCP | Skills Required || 5. Integration & Release | Azure DevOps Test Import | Import test cases and results to Azure DevOps Test Plans | ✅ Yes (Azure DevOps) | ✅ Yes |## Testing & Test Generation

### Prompts Requiring MCP (6 total)

|--------|-------|-----|-----------------|

| MCP Server | Used By | Count |

|------------|---------|:-----:|| **RCA Test Failures** | `prompt.md`, `README.md` | GitLab | Test result interpretation, debugging || 6. Reporting & Dashboards | Monthly Activity Report | Generate monthly activity and test metrics reports | ❌ No | ❌ No |

| Jira | Jira Test Generation, Impact Analysis, Jira-GitLab Analysis, Monthly Report | 4 |

| GitLab | RCA Test Failures, Impact Analysis, GitLab MR Analysis, Jira-GitLab Analysis | 4 || **Impact Analysis** | `prompt.md`, `README.md` | Jira, GitLab | Release planning, dependency analysis |

| Azure DevOps | Azure DevOps Import | 1 |

### 1. Generic Application Test Case Generation

### Prompts Without MCP (7 total)

### 4️⃣ Code Quality (`4-code-quality/`)

- Manual Test Cases

- User Stories## Summary

- Playwright Tests

- Playwright FrameworkPrompts for reviewing production code and ensuring best practices.

- Playwright Code Review

- Code Review**Location**: `Manuel_Tests_Generation/test-case-generation/`

---| Prompt | Files | MCP | Skills Required |

## Quick Reference|--------|-------|-----|-----------------|- **Total Prompts**: 12**Version**: 2.0 (Generic Template)

### By Use Case| **Code Review** | `prompt.md`, `README.md` | ❌ | Programming best practices, security |

**Generate Tests**- **Prompts Requiring MCP**: 6

- From requirements → [Manual Test Cases](./1-test-generation/manual-test-cases/)

- From Jira → [Jira Test Generation](./1-test-generation/from-jira-stories/)### 5️⃣ Integration & Release (`5-integration-release/`)

- Playwright templates → [Playwright Tests](./1-test-generation/playwright-tests/)

- **Prompts Requiring Config Files**: 2**Description**: Generate comprehensive manual test cases from requirements documents (SFDs, User Stories, Azure DevOps work items). Supports multiple input sources and generates organized test suites with positive, negative, and edge cases.

**Build Automation**

- Framework setup → [Playwright Framework](./2-test-automation/playwright-framework/)Prompts for coordinating with external tools and preparing releases.

- Review test code → [Playwright Code Review](./2-test-automation/playwright-code-review/)

### MCP Required By**Key Features**:

**Analyze & Debug**

- Test failures → [RCA Test Failures](./3-test-execution-analysis/rca-test-failures/)| Prompt | Files | MCP | Skills Required |

- Predict impact → [Impact Analysis](./3-test-execution-analysis/impact-analysis/)

|--------|-------|-----|-----------------|- **Jira MCP**: 3 prompts (From Jira Stories, Impact Analysis, Jira-GitLab Release Analysis)- Multi-source input (SFD, User Stories, Azure DevOps)

**Review Code**

- Test code → [Playwright Code Review](./2-test-automation/playwright-code-review/)| **GitLab MR Analysis** | `prompt.md`, `README.md` | GitLab | Git, Code review principles |

- Production code → [Code Review](./4-code-quality/code-review/)

| **Jira-GitLab Release Analysis** | `prompt.md`, `README.md` | Jira, GitLab | Release management, issue tracking |- **GitLab MCP**: 3 prompts (GitLab MR Analysis, Impact Analysis, Jira-GitLab Release Analysis)- Configurable test generation preferences

**Integration & Release**

- GitLab MRs → [GitLab MR Analysis](./5-integration-release/gitlab-mr-analysis/)| **Azure DevOps Import** | `prompt.md`, `README.md` | Azure DevOps | Test Plans, Azure DevOps structure |

- Coordinate tools → [Jira-GitLab Analysis](./5-integration-release/jira-gitlab-release-analysis/)

- Azure DevOps → [Azure DevOps Import](./5-integration-release/azure-devops-test-import/)- **Azure DevOps MCP**: 1 prompt (Azure DevOps Test Import)- Automatic test organization by scenario type

**Reporting**### 6️⃣ Reporting & Dashboards (`6-reporting-dashboards/`)

- Monthly metrics → [Monthly Report](./6-reporting-dashboards/monthly-activity-report/)

- Traceability matrix generation

---

Prompts for generating reports and metrics.

## File Structure

### Configuration Files- Coverage analysis

Each prompt folder contains:

| Prompt | Files | MCP | Skills Required |

```

prompt-folder/|--------|-------|-----|-----------------|1. **Impact Analysis** - `jira-gitlab-analysis-params.example.json`| Property | Value |

├── README.md    # Setup instructions and usage guide

├── prompt.md    # Main prompt template| **Monthly Activity Report** | `prompt.md`, `README.md` | Jira (optional) | Data analysis, reporting |

├── examples/    # Sample outputs (optional)

└── config/      # Configuration examples (optional)2. **Azure DevOps Test Import** - Configuration example in folder| ----------------------------- | ---------------------------------------------------- |

```

---

---

| **Tools Used** | File system, grep search, semantic search |

## Getting Started

## 🔧 MCP Requirements Summary

1. Browse the summary table above

2. Navigate to the prompt's folder## Usage| **MCPs Required** | Azure DevOps MCP (optional, for work item retrieval) |

3. Read the `README.md` for setup instructions

4. Copy `prompt.md` into Copilot Chat### Optional MCP Integration

5. Customize placeholders for your project

6. Execute and iterate| Tool | Used By | Optional || **JSON Config Required** | ✅ Yes (`test-generation-config.json`) |

For MCP configuration, see the [main README](./README.md#mcp-configuration-guide).|------|---------|:--------:|

---| **Jira** | Test Generation from Jira, Impact Analysis, Jira-GitLab Release Analysis, Monthly Report | Monthly Report |1. Find your prompt in the table above| **Placeholder Customization** | ✅ Yes (Application name, modules, project code) |

**Version**: 1.0 | **GitLab** | RCA Analysis, Impact Analysis, GitLab MR Analysis, Jira-GitLab Release Analysis | ❌ |

**Maintainer**: Software Factory Team

| **Azure DevOps** | Azure DevOps Import | ❌ |2. Navigate to the corresponding category folder (1-6)| **Input Sources** | SFD documents, User Stories, Azure DevOps work items |

### Zero MCP Required3. Locate the prompt folder by name| **Output Location** | `generated-tests/<PROJECT_CODE>/` |

- Manual Test Cases

- User Stories4. If MCP is required, configure access first (see README in prompt folder)

- Playwright Tests

- Playwright Framework5. Copy the `prompt.md` and customize as needed**Configuration File**: `test-generation-config.json`

- Playwright Code Review

- Code Review6. If a config file is needed, copy the example file and modify

---

## 🚀 Quick Access by Use Case### 2. Generic Application User Story Generation

### Testing & QA**Location**: `Manuel_Tests_Generation/user-story-generation/`

- **Generate test cases** → [Manual Test Cases](./1-test-generation/manual-test-cases/)**Version**: 2.0 (Generic Template)

- **Create user stories** → [User Stories](./1-test-generation/user-stories/)

- **Review test code** → [Playwright Code Review](./2-test-automation/playwright-code-review/)**Description**: Generate Azure DevOps-compatible user stories from Functional Specification Documents (FSD) with Given-When-Then acceptance criteria, priority, effort estimates, and business value assessments.

- **Analyze failures** → [RCA Analysis](./3-test-execution-analysis/rca-test-failures/)

- **Predict test impact** → [Impact Analysis](./3-test-execution-analysis/impact-analysis/)**Key Features**:

### Automation & Development- Automatic story hierarchy generation

- **Build test framework** → [Playwright Framework](./2-test-automation/playwright-framework/)- Given-When-Then acceptance criteria format

- **Review production code** → [Code Review](./4-code-quality/code-review/)- Priority and effort estimation

- **Analyze PRs** → [GitLab MR Analysis](./5-integration-release/gitlab-mr-analysis/)- Business value assessment

- Traceability matrix with FSD sections

### Integration & Release

- **Coordinate release** → [Jira-GitLab Analysis](./5-integration-release/jira-gitlab-release-analysis/)| Property | Value |

- **Import to Azure DevOps** → [Azure DevOps Import](./5-integration-release/azure-devops-test-import/)| ----------------------------- | ------------------------------------------------ |

- **Generate reports** → [Monthly Report](./6-reporting-dashboards/monthly-activity-report/)| **Tools Used** | File system, document parser |

| **MCPs Required** | ❌ None (Azure DevOps project access required) |

### From External Tools| **JSON Config Required** | ❌ No |

- **From Jira issues** → [Jira Test Generation](./1-test-generation/from-jira-stories/)| **Placeholder Customization** | ✅ Yes (Application name, modules, project info) |

| **Input Sources** | Functional Specification Documents (FSD) |

---| **Output Location** | `user-stories/<PROJECT_CODE>/` |

## 📖 File Structure**Output Files**: `US_INDEX.md`, `US_HIERARCHY.md`, `US_TRACEABILITY_MATRIX.md`, individual story files

Each prompt folder contains:---

```### 3. Jira User Story Test Case Generator

prompt-name/

├── README.md           # Setup instructions, MCP config, customization guide**Location**: `Jira/test-generation-from-jira-stories/`

├── prompt.md           # Main prompt template (copy into Copilot Chat)**Version**: 1.0

├── examples/           # Sample outputs (if applicable)

└── config/             # Configuration examples (if applicable)**Description**: Generate comprehensive manual E2E test cases directly from Jira user stories using MCP server integration. Provides full requirements coverage, test case generation, and regression suite recommendations based on risk assessment.

```

**Key Features**:

---

- Direct Jira integration via MCP

## 🎯 Getting Started- Multiple test types (functional, integration, security, performance, accessibility, usability)

- Negative test scenario generation

1. **Browse** this inventory to find the prompt that matches your task- Regression suite recommendations

2. **Navigate** to the prompt's folder using the location path- Requirements coverage analysis

3. **Read** the `README.md` for setup and customization instructions

4. **Copy** the `prompt.md` content into GitHub Copilot Chat| Property | Value |

5. **Customize** placeholder values for your project| ----------------------------- | -------------------------------------------- |

6. **Execute** and iterate| **Tools Used** | File system, document generator |

| **MCPs Required** | ✅ Yes (Jira MCP - Docker-based) |

---| **JSON Config Required** | ✅ Yes (`config.json`) |

| **Placeholder Customization** | ⚠️ Minimal (Jira project key and story keys) |

## 📝 Notes| **Input Sources** | Jira user stories with acceptance criteria |

| **Output Location** | `./generated-tests/` (configurable) |

- All prompts are generic and customizable for any project

- MCP configuration is optional for most prompts but recommended for enhanced functionality**Configuration File**: `config.json` with Jira project details and test preferences

- Detailed setup instructions are in each prompt's individual README

- For MCP configuration details, see [README.md](./README.md#mcp-configuration-guide)---

---### 4. Azure DevOps Test Import

**Version**: 1.0 **Location**: `Azure_DevOps/test-import/`

**Last Updated**: December 2024 **Version**: 1.0

**Total Prompts**: 13

**Categories**: 6**Description**: Import test cases from markdown files to Azure DevOps Test Plans with proper field mapping and suite organization (Positive/Negative/Edge cases).

**Key Features**:

- Markdown to Azure DevOps test case conversion
- Automatic suite organization
- Field mapping customization
- Test configuration assignment
- Import validation

| Property                      | Value                                            |
| ----------------------------- | ------------------------------------------------ |
| **Tools Used**                | File system reader, Azure DevOps API             |
| **MCPs Required**             | ✅ Yes (Azure DevOps MCP)                        |
| **JSON Config Required**      | ✅ Yes (`azure-testplan-config.json`)            |
| **Placeholder Customization** | ⚠️ Minimal (Test plan IDs, organization details) |
| **Input Sources**             | Generated test markdown files                    |
| **Output Location**           | Azure DevOps Test Plans (cloud)                  |

**Configuration File**: `azure-testplan-config.json`

---

## Integration & Release Management

### 5. GitLab Merge Request Analysis

**Location**: `GitLab/merge-request-analysis/`  
**Version**: 1.0

**Description**: Analyze GitLab merge requests by finding them based on branch criteria and examining code changes comprehensively. Provides detailed impact assessment and change summary.

**Key Features**:

- Branch-based MR discovery
- Diff analysis with impact assessment
- Commit details examination
- File modification summary
- Potential impact analysis

| Property                      | Value                                 |
| ----------------------------- | ------------------------------------- |
| **Tools Used**                | GitLab API wrapper                    |
| **MCPs Required**             | ✅ Yes (GitLab MCP)                   |
| **JSON Config Required**      | ❌ No                                 |
| **Placeholder Customization** | ⚠️ Runtime (Project ID, branch names) |
| **Input Sources**             | GitLab merge requests                 |
| **Output Location**           | Markdown analysis report              |

---

### 6. Jira-GitLab Release Analysis

**Location**: `Jira/jira-gitlab-release-analysis/`  
**Version**: 1.0

**Description**: Cross-platform analysis tool that connects Jira issues with related GitLab merge requests for comprehensive release validation and change tracking.

**Key Features**:

- Jira issue filtering by status/release
- GitLab MR discovery and linking
- Code change summaries per issue
- Release readiness assessment
- Cross-platform traceability

| Property                      | Value                                   |
| ----------------------------- | --------------------------------------- |
| **Tools Used**                | Jira API, GitLab API                    |
| **MCPs Required**             | ✅ Yes (Jira MCP + GitLab MCP)          |
| **JSON Config Required**      | ❌ No                                   |
| **Placeholder Customization** | ⚠️ Runtime (Project keys, release info) |
| **Input Sources**             | Jira issues, GitLab merge requests      |
| **Output Location**           | Markdown analysis report                |

---

## Automation Frameworks

### 7. Playwright Framework Generation

**Location**: `Playwright/framework-generation/`  
**Version**: 1.0

**Description**: Complete Playwright test automation framework generator using TypeScript. Creates production-ready framework with Page Object Models, test specifications, configuration management, and utilities.

**Key Features**:

- Full framework scaffolding
- Page Object Model generation
- Test specification templates
- Configuration management
- Utility functions and test data generators
- Custom fixtures

| Property                      | Value                                                                |
| ----------------------------- | -------------------------------------------------------------------- |
| **Tools Used**                | File system, code generator                                          |
| **MCPs Required**             | ✅ Yes (Playwright MCP - for exploration)                            |
| **JSON Config Required**      | ❌ No (uses Playwright config)                                       |
| **Placeholder Customization** | ⚠️ Runtime (Application name, URL, test scenarios)                   |
| **Input Sources**             | Application exploration via Playwright MCP                           |
| **Output Location**           | Complete project structure (`pages/`, `tests/`, `config/`, `utils/`) |

**Important**: Requires exploratory testing with Playwright MCP BEFORE code generation

---

### 8. Playwright Test Generation Template

**Location**: `Playwright/test-generation-template/`  
**Version**: 1.0

**Description**: Simple template for generating individual Playwright tests from user scenarios without full framework setup. Ideal for adding tests to existing Playwright projects.

**Key Features**:

- Single test generation
- Scenario-based approach
- Minimal setup required
- TypeScript test format
- Assertion recommendations

| Property                      | Value                                           |
| ----------------------------- | ----------------------------------------------- |
| **Tools Used**                | Code generator                                  |
| **MCPs Required**             | ❌ No (optional Playwright MCP for exploration) |
| **JSON Config Required**      | ❌ No                                           |
| **Placeholder Customization** | ⚠️ Runtime (Test scenario, feature name)        |
| **Input Sources**             | Test scenario description                       |
| **Output Location**           | TypeScript test file                            |

---

## Code Quality & Review

### 9. Playwright Code Review (TypeScript)

**Location**: `Playwright/code-review/`  
**Version**: 1.0

**Description**: Advanced, adaptive code review agent for Playwright + TypeScript test automation projects. Provides structured, severity-prioritized reviews for Page Object Model classes, test specifications, service classes, and utility modules with automatic review artifact persistence.

**Key Features**:

- Intelligent file classification (Page Object, Spec, Service, Utility)
- Severity-based prioritization (Critical/High/Medium/Low)
- Comprehensive checklists for each artifact type
- SQL injection detection in service classes
- Automatic review artifact creation in `reviews/` folder
- Actionable improvements with before/after examples
- Zero MCP dependencies (works with file selections)

| Property                      | Value                                                          |
| ----------------------------- | -------------------------------------------------------------- |
| **Tools Used**                | File analysis, code pattern detection                          |
| **MCPs Required**             | ❌ None (pure code review)                                     |
| **JSON Config Required**      | ❌ No                                                          |
| **Placeholder Customization** | ❌ None (analyzes selected code)                               |
| **Input Sources**             | Selected code or open files in VS Code                         |
| **Output Location**           | Inline response + `reviews/<type>/` with markdown review files |

**Review Dimensions**:

- **Page Objects**: Locator strategy, method design, assertion placement, error handling, DRY
- **Test Specs**: AAA pattern, test structure, data isolation, assertion best practices
- **Services**: Query safety (SQL injection), API structure, error handling, type safety
- **Utilities**: Pure functions, DRY, unit test coverage, documentation

**Output Format**: Structured review with Review Summary, Actionable Improvements (enumerated with severity), Additional Improvements, and Optional Inline Comments

---

## Analysis & Diagnostics

### 10. RCA (Root Cause Analysis) from Test Results

**Location**: `Rca_Analysis/`  
**Version**: 1.0

**Description**: Perform comprehensive root cause analysis on test failures using HTML/XML test results files (JUnit, TestNG, Playwright, Cypress). Analyzes failure patterns, correlates with recent code changes via GitLab MCP, and provides actionable recommendations with confidence scoring.

**Key Features**:

- Multi-format test result parsing (JUnit XML, TestNG XML, Playwright JSON/HTML, Cypress JSON, generic HTML)
- Failure pattern analysis and categorization
- GitLab integration for recent code changes correlation
- AI-powered root cause hypothesis generation
- Confidence scoring for failure analysis
- Test history tracking and flakiness detection
- Actionable fix recommendations with code examples

| Property                      | Value                                                   |
| ----------------------------- | ------------------------------------------------------- |
| **Tools Used**                | File system reader, XML/JSON parser, pattern analyzer   |
| **MCPs Required**             | ✅ Yes (GitLab MCP for code change correlation)         |
| **JSON Config Required**      | ✅ Yes (`rca_config.json`)                              |
| **Placeholder Customization** | ⚠️ Minimal (Project paths, GitLab project ID)           |
| **Input Sources**             | HTML/XML test result files, test execution logs         |
| **Output Location**           | `rca-reports/` with HTML reports and JSON analysis data |

**Configuration File**: `rca_config.json` with test result paths, GitLab settings, and analysis preferences

**Supported Test Frameworks**: JUnit, TestNG, Playwright, Cypress, Jest, Mocha, NUnit

---

### 11. Impact Analysis - Predictive Test Maintenance

**Location**: `Impact_Analysis/`  
**Version**: 1.0

**Description**: Predict test maintenance needs and estimate effort for upcoming releases by analyzing JIRA issues and GitLab code changes. Provides sprint planning recommendations with before/after code examples and prioritized action plans.

**Key Features**:

- Release content analysis via JIRA and GitLab MCPs
- Code change impact prediction on test suites
- Effort estimation with 4 complexity levels (0.5h - 16h)
- Before/after code examples for test updates
- Confidence scoring (40% File Match, 30% Component, 20% Code Analysis, 10% Naming)
- Sprint planning recommendations with capacity analysis
- Prioritized maintenance action plan (HIGH/MEDIUM/LOW)
- HTML report with effort breakdown table

| Property                      | Value                                                                 |
| ----------------------------- | --------------------------------------------------------------------- |
| **Tools Used**                | File system reader, code analyzer, test specification parser          |
| **MCPs Required**             | ✅ Yes (JIRA MCP + GitLab MCP)                                        |
| **JSON Config Required**      | ✅ Yes (`impact_config.json`)                                         |
| **Placeholder Customization** | ⚠️ Minimal (JIRA project key, GitLab project ID, test directories)    |
| **Input Sources**             | JIRA release issues, GitLab merge requests, test specification files  |
| **Output Location**           | `impact-analysis-reports/` with HTML report and JSON effort breakdown |

**Configuration File**: `impact_config.json` with effort estimation rates, test directories, and project mappings

**Use Case**: "What test maintenance is needed for this release, and how much effort will it take?" - Answers BEFORE deploying changes

---

## Reporting

### 12. Monthly Activity Report Generator

**Location**: `Reporting/monthly-activity-report/`  
**Version**: 1.0

**Description**: Generate comprehensive monthly activity reports from project management data (Jira, Azure DevOps) with optional automated distribution to Google Chat.

**Key Features**:

- Multi-source data aggregation
- Categorized work breakdown
- Key achievements highlighting
- Risks and blockers tracking
- Lessons learned documentation
- Google Chat integration for distribution
- Validation checklist

| Property                      | Value                                                                   |
| ----------------------------- | ----------------------------------------------------------------------- |
| **Tools Used**                | Data aggregation, report generator                                      |
| **MCPs Required**             | ⚠️ Optional (Jira MCP for automation, Google Chat MCP for distribution) |
| **JSON Config Required**      | ❌ No (uses webhook URL)                                                |
| **Placeholder Customization** | ✅ Yes (Project name, period, categories, webhook)                      |
| **Input Sources**             | Jira/Azure DevOps completed work items                                  |
| **Output Location**           | Markdown report + Google Chat JSON card                                 |

**Integration**: Can use Jira MCP for automated data collection and Google Chat MCP for automated posting

---

## Quick Reference Table

| #   | Prompt Name                               | Category     | MCPs Required           | JSON Config | Placeholders | Version |
| --- | ----------------------------------------- | ------------ | ----------------------- | ----------- | ------------ | ------- |
| 1   | Generic Application Test Case Generation  | Testing      | Azure DevOps (optional) | ✅ Yes      | ✅ Yes       | 2.0     |
| 2   | Generic Application User Story Generation | Testing      | ❌ None                 | ❌ No       | ✅ Yes       | 2.0     |
| 3   | Jira User Story Test Case Generator       | Testing      | ✅ Jira                 | ✅ Yes      | ⚠️ Minimal   | 1.0     |
| 4   | Azure DevOps Test Import                  | Testing      | ✅ Azure DevOps         | ✅ Yes      | ⚠️ Minimal   | 1.0     |
| 5   | GitLab Merge Request Analysis             | Integration  | ✅ GitLab               | ❌ No       | ⚠️ Runtime   | 1.0     |
| 6   | Jira-GitLab Release Analysis              | Integration  | ✅ Jira + GitLab        | ❌ No       | ⚠️ Runtime   | 1.0     |
| 7   | Playwright Framework Generation           | Automation   | ✅ Playwright           | ❌ No       | ⚠️ Runtime   | 1.0     |
| 8   | Playwright Test Generation                | Automation   | ❌ None                 | ❌ No       | ⚠️ Runtime   | 1.0     |
| 9   | Playwright Code Review (TypeScript)       | Code Quality | ❌ None                 | ❌ No       | ❌ None      | 1.0     |
| 10  | Monthly Activity Report                   | Reporting    | ⚠️ Optional             | ❌ No       | ✅ Yes       | 1.0     |
| 11  | RCA from Test Results                     | Analysis     | ✅ GitLab               | ✅ Yes      | ⚠️ Minimal   | 1.0     |
| 12  | Impact Analysis - Predictive Maintenance  | Analysis     | ✅ Jira + GitLab        | ✅ Yes      | ⚠️ Minimal   | 1.0     |

---

## Legend

### MCP Requirements

- ✅ **Yes**: MCP server required for functionality
- ⚠️ **Optional**: MCP enhances functionality but not mandatory
- ❌ **None**: No MCP required

### JSON Config

- ✅ **Yes**: JSON configuration file required
- ❌ **No**: No configuration file needed

### Placeholder Customization

- ✅ **Yes**: Extensive placeholder customization needed (documented in PLACEHOLDER_GUIDE.md)
- ⚠️ **Minimal**: Few placeholders, typically IDs or keys
- ⚠️ **Runtime**: Placeholders provided at runtime during prompt execution

---

## Getting Started

### For Prompts with Placeholders (✅ Yes)

1. Navigate to the prompt directory
2. Open `PLACEHOLDER_GUIDE.md` for customization instructions
3. Update `prompt.md` placeholders with your application details
4. Review `README.md` for usage instructions

### For Prompts with JSON Config (✅ Yes)

1. Copy the configuration template from README.md
2. Create config file with your project details
3. Reference config file when running the prompt

### For Prompts with MCPs (✅ Yes)

1. Configure required MCP servers in your MCP settings
2. Verify MCP server connectivity before running prompt
3. Review MCP configuration section in README.md

---

## Maintenance Notes

### Version History

- **v2.0** (Generic Templates): Test Case Generation, User Story Generation - Converted to generic application templates
- **v1.0** (Initial Release): All other prompts

### Future Enhancements

- [x] ~~Add prompt for test execution reporting~~ (RCA Analysis - v1.0)
- [x] ~~Add prompt for test impact analysis~~ (Impact Analysis - v1.0)
- [ ] Create prompt for defect analysis
- [ ] Develop prompt for test coverage analysis
- [ ] Add prompt for API test generation

### Contributing

To add new prompts to this inventory:

1. Create prompt directory with `prompt.md` and `README.md`
2. Update this inventory file with prompt metadata
3. Follow existing structure and documentation patterns
4. Include version number and last updated date

---

**Inventory Maintained By**: Software Factory Team  
**Contact**: For questions or prompt requests, contact the Test Automation Factory team
