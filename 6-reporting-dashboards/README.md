# 6. Reporting & Dashboards

Generate reports, dashboards, and insights:

- Activity and metrics reports
- Team performance dashboards
- Executive summaries

## Contents

### 📊 monthly-activity-report

Generate comprehensive monthly activity reports for team communication.

- **Use when**: Need to report on team activities, test execution, and metrics
- **Script**: `monthly-report`
- **Output**: Formatted reports for Slack, email, dashboards
- **Key MCPs**: File access, workspace tools
- **Input**: Activity data, test results, metrics
- **See**: [monthly-activity-report/README.md](./monthly-activity-report/README.md)

## Future Expansions

This category will expand to include:

- **Test Metrics Dashboard** - Real-time test execution metrics
- **Quality Metrics Dashboard** - Code quality and coverage trends
- **Performance Dashboard** - Test execution performance
- **Team Dashboard** - Team productivity and velocity
- **Executive Dashboard** - High-level business metrics

## Typical Workflow

```
Month Completes
    ↓
Gather Metrics
    ↓
Generate Report (monthly-report)
    ↓
Share with Team
    ↓
Archive & Analyze Trends
```

## Report Types

### Monthly Activity Report

- Team activities and accomplishments
- Test execution summary
- Defects and issues summary
- Recommendations for next month

Format support:

- Google Chat messages (webhooks)
- Email templates
- Slack messages
- Markdown documents

## Next Steps

- **[1-test-generation](../1-test-generation/)** - Plan next month's work
- **[3-test-execution-analysis](../3-test-execution-analysis/)** - Analyze execution data for reports
- **[5-integration-release](../5-integration-release/)** - Coordinate releases
