---
description: Analyze GitLab merge requests and code changes
version: "1.0.0"
author: Software Factory Team
input:
  - gitlab_project_id
  - source_branch
  - target_branch
mcp:
  - gitlab
---

﻿# GitLab Merge Request Analysis Prompt

## Instructions
This prompt template guides you through analyzing a GitLab merge request by finding it based on branch criteria, examining its changes, and generating a comprehensive summary.

## Required Information
- **Project ID**: [Enter the GitLab project ID, e.g., 4003]
- **Source Branch**: [Enter the source branch name, e.g., <YOUR_PROJECT_KEY>-44223]
- **Target Branch(es)**: [Enter target branch(es), e.g., major, minor]

## Analysis Steps

### Step 1: Find the Merge Request
Use the GitLab-MCP integration to search for merge requests with the specified criteria:

```
I need to find merge requests in GitLab project [PROJECT_ID] where:
- Source branch is: [SOURCE_BRANCH]
- Target branch is: [TARGET_BRANCH]

Please search for these merge requests and provide their basic details.
```

### Step 2: Examine Merge Request Diffs
Once a specific merge request is identified, request its code changes:

```
For merge request #[MR_ID] in project [PROJECT_ID], please show me the diffs (code changes) that were included in this merge request.
```

### Step 3: Get Commit Details
To understand the purpose of the merge request better, get information about the merge commit:

```
Please provide details for the merge commit [COMMIT_SHA] in project [PROJECT_ID], including commit message, author, and statistics.
```

### Step 4: Request a Summary Analysis
Ask for a comprehensive analysis of the changes:

```
Based on the diffs and commit information for merge request #[MR_ID], please provide:
1. An overview of the changes
2. Files modified and their significance
3. Total number of additions and deletions
4. Key functionality changes or enhancements
5. Any potential impacts on the codebase
```

## Example

Here's an example of using this workflow:

```
I need to find merge requests in GitLab project 4003 where:
- Source branch is: <YOUR_PROJECT_KEY>-44223
- Target branch is: major

Please search for these merge requests and provide their basic details.

[After getting MR details]

For merge request #17590 in project 4003, please show me the diffs (code changes) that were included in this merge request.

[After seeing diffs]

Please provide details for the merge commit fa464f0e44a6ad6209ad81dbe59871b49115b8a7 in project 4003, including commit message, author, and statistics.

[After getting commit details]

Based on the diffs and commit information for merge request #17590, please provide:
1. An overview of the changes
2. Files modified and their significance
3. Total number of additions and deletions
4. Key functionality changes or enhancements
5. Any potential impacts on the codebase
```

## Output Format

The final analysis should be structured as follows:

```markdown
# Merge Request Analysis: [MR_TITLE] (#[MR_ID])

## Overview
[Brief description of the merge request purpose]

## Merge Request Details
- **MR ID**: [MR_ID]
- **Title**: [MR_TITLE]
- **Source Branch**: [SOURCE_BRANCH]
- **Target Branch**: [TARGET_BRANCH]
- **Author**: [AUTHOR]
- **Merged on**: [MERGE_DATE]
- **Additions**: [NUM_ADDITIONS]
- **Deletions**: [NUM_DELETIONS]

## Files Modified
[List of modified files with brief description of changes]

## Key Functionality Changes
[Detailed explanation of main functional changes]

## Potential Impacts
[Analysis of how these changes might affect the broader codebase]

## Summary
[Concise wrap-up of the main points]
```

