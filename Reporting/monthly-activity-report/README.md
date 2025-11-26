# Monthly Activity Report Generator

## 📋 Overview

This prompt template generates comprehensive monthly activity reports from project management data (Jira, Azure DevOps, etc.) and optionally publishes them to Google Chat for team distribution.

**Use Case**: Automated monthly reporting for test automation teams, development teams, or any project tracking completed work items.

## ✅ Prerequisites

- **Data Source**: Access to Jira, Azure DevOps, or similar project tracking tool
- **MCP Server** (Optional): Jira MCP or Azure DevOps MCP for automated data retrieval
- **Google Chat Webhook** (Optional): For automated report distribution

## 🔧 MCP Configuration

### Option 1: Jira MCP (for Jira-based reporting)

Add to your `mcp.json`:

```json
{
  "servers": {
    "Jira": {
      "command": "docker",
      "args": [
        "run",
        "--rm",
        "-i",
        "-e",
        "JIRA_URL",
        "-e",
        "JIRA_USERNAME",
        "-e",
        "JIRA_SSL_VERIFY",
        "mcp-atlassian:latest",
        "--jira-personal-token=YOUR_JIRA_TOKEN"
      ],
      "env": {
        "JIRA_URL": "https://your-jira-instance.com",
        "JIRA_USERNAME": "your.email@company.com",
        "JIRA_PERSONAL_TOKEN": "YOUR_JIRA_TOKEN",
        "JIRA_SSL_VERIFY": "false"
      },
      "type": "stdio"
    }
  }
}
```

### Option 2: Google Chat MCP (for report distribution)

```json
{
  "servers": {
    "GoogleChat": {
      "type": "stdio",
      "command": "docker",
      "args": [
        "run",
        "-i",
        "--rm",
        "-e",
        "GOOGLE_CHAT_WEBHOOK_URL",
        "mcp-google-chat:latest"
      ],
      "env": {
        "GOOGLE_CHAT_WEBHOOK_URL": "https://chat.googleapis.com/v1/spaces/YOUR_SPACE/messages?key=KEY&token=TOKEN"
      }
    }
  }
}
```

**How to get Google Chat Webhook:**

1. Open Google Chat space → Space name → Apps & Integrations
2. Click "Webhooks" → "Add webhook"
3. Copy the webhook URL

## 📝 Customization Guide

### Step 1: Update Project Information

Replace these placeholders in `monthly-activity-report.md`:

| Placeholder               | Replace With      | Example                  |
| ------------------------- | ----------------- | ------------------------ |
| `<period>`                | Reporting period  | `June 2025`, `2025-Q2`   |
| `Project: TAF`            | Your project name | `Project: MyProject`     |
| `Test Automation Factory` | Your team name    | `Development Team Alpha` |

### Step 2: Configure Data Source

Update the **Data Parameters & Source** section:

```markdown
## Data Parameters & Source

- Project: **YOUR_PROJECT_NAME**
- Period: **YOUR_PERIOD** (e.g., June 2025)
- Status: Completed tasks (Done, Closed, etc.)
- Data source: **[Jira | Azure DevOps | Database | CSV]**
- Data collection: **[Manual | Automated via MCP]**
```

### Step 3: Customize Categories

Modify categories to match your workflow in the **Completed Work By Category** section:

**Default categories:**

- Framework & Infrastructure Improvements
- Test Development & Maintenance
- Bug Fixes
- Integration & Configuration
- Training & Documentation

**Replace with your categories**, e.g.:

- Feature Development
- Bug Fixes
- Code Reviews
- DevOps & CI/CD
- Documentation

### Step 4: Update Google Chat Webhook (if using)

Replace the default webhook URL with your own:

```markdown
**Google Space URL:** `YOUR_WEBHOOK_URL_HERE`

If not specified, use the default:
`https://chat.googleapis.com/v1/spaces/YOUR_SPACE/messages?key=YOUR_KEY&token=YOUR_TOKEN`
```

### Step 5: Adjust Report Sections

Keep or remove sections based on your needs:

- ✅ Keep: Executive Summary, Completed Work, Key Achievements
- ✅ Keep: Upcoming Focus, Validation Checklist
- ⚠️ Optional: Risks & Blockers, Lessons Learned

## 🚀 Usage

### Basic Usage (Manual Data Collection)

1. **Gather data** from your project tracking tool (export to CSV, query Jira, etc.)
2. **Load the prompt**: Open `monthly-activity-report.md` in Copilot Chat
3. **Provide period**: When prompted, specify the reporting period (e.g., "June 2025")
4. **Review output**: Copilot generates the report structure
5. **Fill in details**: Add task summaries, metrics, and achievements
6. **Send to Google Chat** (optional): Use the generated JSON card format

### Advanced Usage (Automated with MCP)

1. **Configure Jira MCP** (see MCP Configuration above)
2. **Load the prompt** with MCP tools enabled
3. **Provide JQL query** (optional): Specify Jira query to fetch completed tasks
   ```
   project = MYPROJECT AND status IN (Done, Closed) AND resolved >= 2025-06-01 AND resolved <= 2025-06-30
   ```
4. **Copilot fetches data** automatically from Jira
5. **Review and refine** generated report
6. **Publish to Google Chat** using the Google Chat MCP tool

### Example Prompt Invocation

```
/prompt monthly-activity-report

Generate monthly activity report for Project X covering June 2025.
Data source: Jira project "PROJ"
Status: Done, Closed
Include: Tasks completed between June 1-30, 2025
```

## 📤 Output Format

The prompt generates:

1. **Markdown Report** with sections:

   - Executive Summary
   - Completed Work by Category
   - Detailed Task Breakdown
   - Key Achievements
   - Risks & Blockers
   - Lessons Learned
   - Upcoming Focus

2. **Google Chat JSON Card** (optional):
   - Formatted for direct posting to Google Chat
   - Includes all report sections in card format
   - Ready to use with webhook or MCP tool

## 💡 Tips

- **Regular Schedule**: Run this prompt at the end of each month for consistency
- **Save Historical Reports**: Keep generated reports in a `reports/` folder for reference
- **Customize Metrics**: Add team-specific KPIs (velocity, defect density, etc.)
- **Automate Distribution**: Use Google Chat MCP to automatically post reports
- **Combine with Dashboards**: Link report to live dashboards (Jira, Azure DevOps, Grafana)

## 🔍 Troubleshooting

### Issue: Data not retrieved from Jira

**Solution:**

- Verify Jira MCP configuration is correct
- Check Jira token has read permissions for project
- Verify JQL query returns results in Jira web UI
- Check Jira instance URL is correct (include `https://`)

### Issue: Google Chat webhook fails

**Solution:**

- Verify webhook URL is correct (copy from Google Chat)
- Check webhook hasn't expired (they can be revoked)
- Ensure JSON card format is valid (use online JSON validator)
- Test webhook with `curl` command first

### Issue: Report structure incomplete

**Solution:**

- Ensure all placeholders (`<period>`, `<count>`) are replaced with actual values
- Check validation checklist at end of report
- Review each section for completeness

## 📚 Related Templates

- **Jira Test Generation**: Generate test cases from Jira stories
- **Jira-GitLab Analysis**: Analyze completed work with code changes

---

**Version**: 1.0  
**Last Updated**: November 2025  
**Template Source**: Software Factory Prompt Library
