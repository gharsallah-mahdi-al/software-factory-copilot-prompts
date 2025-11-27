# Software Factory Prompt Inventory

> **Last Updated**: November 2024  
> **Total Prompts**: 12

## 📚 Table of Contents

- [Testing & Test Generation](#testing--test-generation)
- [Integration & Release Management](#integration--release-management)
- [Automation Frameworks](#automation-frameworks)
- [Code Quality & Review](#code-quality--review)
- [Analysis & Diagnostics](#analysis--diagnostics)
- [Reporting](#reporting)
- [Quick Reference Table](#quick-reference-table)

---

## Testing & Test Generation

### 1. Generic Application Test Case Generation

**Location**: `Manuel_Tests_Generation/test-case-generation/`  
**Version**: 2.0 (Generic Template)

**Description**: Generate comprehensive manual test cases from requirements documents (SFDs, User Stories, Azure DevOps work items). Supports multiple input sources and generates organized test suites with positive, negative, and edge cases.

**Key Features**:

- Multi-source input (SFD, User Stories, Azure DevOps)
- Configurable test generation preferences
- Automatic test organization by scenario type
- Traceability matrix generation
- Coverage analysis

| Property                      | Value                                                |
| ----------------------------- | ---------------------------------------------------- |
| **Tools Used**                | File system, grep search, semantic search            |
| **MCPs Required**             | Azure DevOps MCP (optional, for work item retrieval) |
| **JSON Config Required**      | ✅ Yes (`test-generation-config.json`)               |
| **Placeholder Customization** | ✅ Yes (Application name, modules, project code)     |
| **Input Sources**             | SFD documents, User Stories, Azure DevOps work items |
| **Output Location**           | `generated-tests/<PROJECT_CODE>/`                    |

**Configuration File**: `test-generation-config.json`

---

### 2. Generic Application User Story Generation

**Location**: `Manuel_Tests_Generation/user-story-generation/`  
**Version**: 2.0 (Generic Template)

**Description**: Generate Azure DevOps-compatible user stories from Functional Specification Documents (FSD) with Given-When-Then acceptance criteria, priority, effort estimates, and business value assessments.

**Key Features**:

- Automatic story hierarchy generation
- Given-When-Then acceptance criteria format
- Priority and effort estimation
- Business value assessment
- Traceability matrix with FSD sections

| Property                      | Value                                            |
| ----------------------------- | ------------------------------------------------ |
| **Tools Used**                | File system, document parser                     |
| **MCPs Required**             | ❌ None (Azure DevOps project access required)   |
| **JSON Config Required**      | ❌ No                                            |
| **Placeholder Customization** | ✅ Yes (Application name, modules, project info) |
| **Input Sources**             | Functional Specification Documents (FSD)         |
| **Output Location**           | `user-stories/<PROJECT_CODE>/`                   |

**Output Files**: `US_INDEX.md`, `US_HIERARCHY.md`, `US_TRACEABILITY_MATRIX.md`, individual story files

---

### 3. Jira User Story Test Case Generator

**Location**: `Jira/test-generation-from-jira-stories/`  
**Version**: 1.0

**Description**: Generate comprehensive manual E2E test cases directly from Jira user stories using MCP server integration. Provides full requirements coverage, test case generation, and regression suite recommendations based on risk assessment.

**Key Features**:

- Direct Jira integration via MCP
- Multiple test types (functional, integration, security, performance, accessibility, usability)
- Negative test scenario generation
- Regression suite recommendations
- Requirements coverage analysis

| Property                      | Value                                        |
| ----------------------------- | -------------------------------------------- |
| **Tools Used**                | File system, document generator              |
| **MCPs Required**             | ✅ Yes (Jira MCP - Docker-based)             |
| **JSON Config Required**      | ✅ Yes (`config.json`)                       |
| **Placeholder Customization** | ⚠️ Minimal (Jira project key and story keys) |
| **Input Sources**             | Jira user stories with acceptance criteria   |
| **Output Location**           | `./generated-tests/` (configurable)          |

**Configuration File**: `config.json` with Jira project details and test preferences

---

### 4. Azure DevOps Test Import

**Location**: `Azure_DevOps/test-import/`  
**Version**: 1.0

**Description**: Import test cases from markdown files to Azure DevOps Test Plans with proper field mapping and suite organization (Positive/Negative/Edge cases).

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
