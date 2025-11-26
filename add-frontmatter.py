"""
Add YAML frontmatter to APM prompt files
"""

frontmatter_templates = {
    "impact-analysis.prompt.md": """---
description: Predict test maintenance needs and estimate effort for upcoming releases
version: "1.0.0"
author: Software Factory Team
input:
  - jira_project_key
  - gitlab_project_id
  - release_version
mcp:
  - jira
  - gitlab
config_file: impact_config.json
---

""",
    "rca-analysis.prompt.md": """---
description: Perform root cause analysis on test failures from HTML/XML results
version: "1.0.0"
author: Software Factory Team
input:
  - test_results_directory
  - gitlab_project_id
  - lookback_days
mcp:
  - gitlab
config_file: rca_config.json
---

""",
    "test-generation.prompt.md": """---
description: Generate comprehensive manual test cases from requirements
version: "2.0.0"
author: Software Factory Team
input:
  - requirements_source
  - project_code
  - application_name
config_file: test-generation-config.json
---

""",
    "user-story-generation.prompt.md": """---
description: Generate Azure DevOps user stories from FSD documents
version: "2.0.0"
author: Software Factory Team
input:
  - fsd_document_path
  - project_code
  - application_name
---

""",
    "jira-test-generation.prompt.md": """---
description: Generate test cases from Jira user stories
version: "1.0.0"
author: Software Factory Team
input:
  - jira_project_key
  - story_keys
mcp:
  - jira
config_file: config.json
---

""",
    "gitlab-mr-analysis.prompt.md": """---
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

""",
    "playwright-framework.prompt.md": """---
description: Generate complete Playwright test automation framework
version: "1.0.0"
author: Software Factory Team
input:
  - application_name
  - base_url
  - test_scenarios
mcp:
  - playwright
---

""",
    "monthly-report.prompt.md": """---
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

""",
    "azure-test-import.prompt.md": """---
description: Import test cases to Azure DevOps Test Plans
version: "1.0.0"
author: Software Factory Team
input:
  - test_plan_id
  - source_directory
  - organization_url
mcp:
  - azure-devops
config_file: azure-testplan-config.json
---

""",
    "jira-gitlab-release.prompt.md": """---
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

""",
    "playwright-test-template.prompt.md": """---
description: Generate individual Playwright tests from scenarios
version: "1.0.0"
author: Software Factory Team
input:
  - test_scenario
  - feature_name
---

"""
}

import os

prompts_dir = ".apm/prompts"
added_count = 0
skipped_count = 0

for filename, frontmatter in frontmatter_templates.items():
    filepath = os.path.join(prompts_dir, filename)
    
    if not os.path.exists(filepath):
        print(f"⚠️  File not found: {filename}")
        continue
    
    # Read existing content
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Check if already has frontmatter
    if content.startswith('---'):
        print(f"⏭️  Skipped (already has frontmatter): {filename}")
        skipped_count += 1
        continue
    
    # Add frontmatter
    new_content = frontmatter + content
    
    # Write back
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(new_content)
    
    print(f"✅ Added frontmatter: {filename}")
    added_count += 1

print(f"\n{'='*60}")
print(f"✅ Added frontmatter to {added_count} files")
print(f"⏭️  Skipped {skipped_count} files (already had frontmatter)")
print(f"{'='*60}")
