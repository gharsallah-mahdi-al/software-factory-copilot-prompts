# 1. Test Generation

Generate comprehensive test cases, user stories, and test templates from various sources including:

- Functional specifications and design documents
- Jira stories and requirements
- Existing test examples and patterns

## Contents

### 📋 manual-test-cases

Generate manual test cases from functional specifications, design documents, and requirements.

- **Use when**: You have FSD/specification documents and need to create comprehensive test cases
- **Script**: `test-cases-from-requirements`
- **Key MCPs**: File access, workspace tools
- **See**: [manual-test-cases/README.md](./manual-test-cases/README.md)

### 👥 user-stories

Generate formatted user stories from functional specifications or existing documentation.

- **Use when**: You need to create well-structured user stories with acceptance criteria
- **Script**: `user-stories-from-fsd`
- **See**: [user-stories/README.md](./user-stories/README.md)

### 🔗 from-jira-stories

Generate test cases directly from Jira stories and requirements.

- **Use when**: Your requirements are already in Jira and you need to generate tests
- **Script**: `test-cases-from-jira`
- **Key MCPs**: Jira API, file access
- **See**: [from-jira-stories/README.md](./from-jira-stories/README.md)

### 🎭 playwright-tests

Generate Playwright test templates from specifications.

- **Use when**: You need to quickly create Playwright test structure
- **Script**: `playwright-test-template`
- **Key MCPs**: File access, workspace tools
- **See**: [playwright-tests/README.md](./playwright-tests/README.md)

## Typical Workflow

```
Requirements/FSD
    ↓
Generate Test Cases (manual or Jira-based)
    ↓
Generate User Stories (optional)
    ↓
Implement Tests (manual or automated with Playwright)
    ↓
Continue to → 2-test-automation
```

## Next Steps

Once you've generated your test cases, move to:

- **[2-test-automation](../2-test-automation/)** - Framework setup and code review
- **[5-integration-release](../5-integration-release/)** - Import tests to Azure DevOps or GitLab
