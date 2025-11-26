---
description: Analyze Jira issues with related GitLab merge requests for releases
version: "1.0.0"
author: Software Factory Team
input:
  - jira_project_key
  - gitlab_project_id
  - release_version
mcp:
  - jira
  - gitlab
---

﻿For each Jira issue found:

1. Search for merge requests in GitLab project ID `4003` where the source branch matches the Jira issue key concatenated with "\_rc" and the target branch is "rc".
2. For each matching merge request, retrieve the diff and generate a summary of the changes.

## Output Format

For each Jira issue, present:

- **Jira Key & Summary**
- **Status, Priority & Assignee**
- **Related Merge Requests** (if any, with links)
- **Summary of Code Changes** for each MR

---

## Example Output

### <YOUR_PROJECT_KEY>-44758: [FR][CS] Add a control on "phone" and "mobile phone" fields

**Status**: Ready for Production  
**Priority**: Highest  
**Assignee**: FANEL, Teva

**Related Merge Requests**:

1. **[<YOUR_PROJECT_KEY>-44758_rc #17957](https://<YOUR_GITLAB_INSTANCE>/alehos/<YOUR_PROJECT>-cx/<YOUR_PROJECT_KEY>-sf-core/-/merge_requests/17957)**  
   Merged on: 2025-06-20

   **Summary of changes**:

   - Reordered phone fields in the patient record page
   - Updated the mobile phone validation rule to:
     - Apply only to patient records
     - Improve the regex pattern for phone validation
     - Add support for additional international phone formats
   - Added a new validation rule for phone field

---

_Repeat for each issue found._

