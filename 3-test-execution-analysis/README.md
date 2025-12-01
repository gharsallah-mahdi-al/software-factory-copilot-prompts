# 3. Test Execution & Analysis

Analyze test failures, predict impact, and improve test quality:

- Root cause analysis of test failures
- Test impact prediction
- Failure pattern identification

## Contents

### 🔬 rca-test-failures

Perform root cause analysis on test failures to identify issues and improvement areas.

- **Use when**: Tests are failing and you need to understand why
- **Script**: `rca-test-failures`
- **Input**: Test output logs, error messages, stack traces
- **Output**: Analysis with recommendations
- **Key MCPs**: File access, workspace tools
- **See**: [rca-test-failures/README.md](./rca-test-failures/README.md)

### 📊 impact-analysis

Predict the impact of code changes on test suites.

- **Use when**: You need to understand which tests might be affected by changes
- **Script**: `predict-test-impact`
- **Input**: Code diffs, test suite information
- **Output**: Impact analysis with affected test identification
- **Key MCPs**: GitLab/Git API, Jira API
- **See**: [impact-analysis/README.md](./impact-analysis/README.md)

## Typical Workflow

```
Tests Execute
    ↓
Failures Occur
    ↓
Root Cause Analysis (rca-test-failures)
    ↓
Review Impact (impact-analysis)
    ↓
Fix & Re-test
```

## Use Cases

### Debugging Failed Tests

1. Get test logs or error messages
2. Use `rca-test-failures` to analyze
3. Review recommendations
4. Fix identified issues

### Predicting Change Impact

1. Prepare code diff or summary of changes
2. Use `impact-analysis` to predict affected tests
3. Focus testing efforts on high-impact areas
4. Optimize test execution

## Next Steps

- **[1-test-generation](../1-test-generation/)** - Generate additional test cases for gaps
- **[2-test-automation](../2-test-automation/)** - Improve automation code
- **[5-integration-release](../5-integration-release/)** - Share results across teams
