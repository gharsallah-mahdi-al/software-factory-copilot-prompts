# 5. Integration & Release

Coordinate with external tools and prepare for releases:

- GitLab merge request analysis
- Jira and GitLab release coordination
- Test import and integration with Azure DevOps

## Contents

### 🔗 gitlab-mr-analysis

Analyze GitLab merge requests for context and quality insights.

- **Use when**: Reviewing merge requests or need to understand changes
- **Script**: `analyze-gitlab-mr`
- **Key MCPs**: GitLab API
- **Input**: GitLab project and MR details
- **Output**: Analysis with recommendations
- **See**: [gitlab-mr-analysis/README.md](./gitlab-mr-analysis/README.md)

### 📅 jira-gitlab-release-analysis

Coordinate and analyze Jira and GitLab releases together.

- **Use when**: Planning releases across Jira and GitLab
- **Script**: `analyze-jira-gitlab-release`
- **Key MCPs**: Jira API, GitLab API
- **Input**: Jira version/release and GitLab project info
- **Output**: Release analysis and coordination report
- **See**: [jira-gitlab-release-analysis/README.md](./jira-gitlab-release-analysis/README.md)

### 🔄 azure-devops-test-import

Import test cases and results to Azure DevOps Test Plans.

- **Use when**: Need to sync tests with Azure DevOps
- **Script**: `import-tests-to-azure`
- **Key MCPs**: Azure DevOps API
- **Input**: Test cases, test results
- **Output**: Tests imported to Azure Test Plans
- **See**: [azure-devops-test-import/README.md](./azure-devops-test-import/README.md)

## Typical Workflow

```
Testing Complete
    ↓
Analyze GitLab MR (gitlab-mr-analysis)
    ↓
Prepare Release (jira-gitlab-release-analysis)
    ↓
Import to Azure (azure-devops-test-import)
    ↓
Continue to → 6-reporting-dashboards
```

## Tool Coordination

### Prerequisites

- **GitLab API** - Requires GitLab access and tokens
- **Jira API** - Requires Jira access and tokens
- **Azure DevOps API** - Requires Azure DevOps PAT (Personal Access Token)

### Configuration

See each prompt's README for specific MCP setup and configuration requirements.

## Next Steps

- **[6-reporting-dashboards](../6-reporting-dashboards/)** - Generate reports and dashboards
- **[1-test-generation](../1-test-generation/)** - Generate additional tests if needed
- **[2-test-automation](../2-test-automation/)** - Enhance automation based on feedback
