# 🎉 APM Setup Complete - Quick Reference

## What You Have Now

✅ **apm.yml** - Package configuration with 9 runnable scripts
✅ **.apm/** - Directory structure for APM-compatible prompts
✅ **APM_SETUP_GUIDE.md** - Complete setup and conversion guide
✅ **convert-to-apm.ps1** - PowerShell script to copy files
✅ **Updated README.md** - Now includes APM installation instructions

## 🚀 Next Steps (In Order)

### 1. Install APM CLI

```powershell
# Install via pip
pip install apm-cli

# Verify installation
apm --version
```

### 2. Set GitHub Token

```powershell
# Create token at: https://github.com/settings/personal-access-tokens/new
# Permissions: Repository read access

# Set environment variable
$env:GITHUB_APM_PAT = "ghp_your_token_here"

# Or add to PowerShell profile for persistence:
notepad $PROFILE
# Add: $env:GITHUB_APM_PAT = "ghp_your_token_here"
```

### 3. Convert Prompt Files

```powershell
# Run the conversion script
.\convert-to-apm.ps1
```

This will copy all prompt files to `.apm/prompts/` with correct naming.

### 4. Add YAML Frontmatter

You need to add YAML frontmatter to each copied file. Open each file in `.apm/prompts/` and add appropriate frontmatter at the top.

**Example for impact-analysis.prompt.md**:

```yaml
---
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
[Rest of your existing prompt content...]
```

**See APM_SETUP_GUIDE.md** for frontmatter templates for all 9 prompts.

### 5. Test Compilation

```powershell
# Navigate to repository root
cd C:\Users\mahdi.gharsallah\Documents\Copilot-Prompts\Software_Factory_Prompts

# Compile prompts
apm compile --verbose
```

Expected output:

```
✅ Discovered 9 prompts
✅ Generated AGENTS.md
✅ All prompts validated
```

### 6. List Available Scripts

```powershell
apm list
```

You should see:

- test-cases
- user-stories
- jira-tests
- impact-analysis
- rca-analysis
- gitlab-mr
- playwright-framework
- monthly-report
- azure-import

### 7. Test a Prompt Locally

```powershell
# Preview without executing
apm preview impact-analysis --param jira_project_key="TEST"

# Execute a prompt
apm run test-cases --param project_code="SFAC" --param application_name="Test App"
```

### 8. Commit and Push

```powershell
git add apm.yml .apm/ APM_SETUP_GUIDE.md convert-to-apm.ps1
git commit -m "feat: Add APM package structure for distributable prompts"
git push origin main
```

### 9. Create Release Tag (Optional)

```powershell
git tag v1.1.0
git push origin v1.1.0
```

### 10. Test Remote Installation

In a test directory or another machine:

```powershell
# Install from your GitHub repository
apm install your-github-org/software-factory-prompts

# List installed dependencies
apm deps list

# Run an installed prompt
apm run impact-analysis --param jira_project_key="PROJ"
```

## 📋 File Conversion Checklist

After running `convert-to-apm.ps1`, add frontmatter to these files:

- [ ] `.apm/prompts/impact-analysis.prompt.md`
- [ ] `.apm/prompts/rca-analysis.prompt.md`
- [ ] `.apm/prompts/test-generation.prompt.md`
- [ ] `.apm/prompts/user-story-generation.prompt.md`
- [ ] `.apm/prompts/jira-test-generation.prompt.md`
- [ ] `.apm/prompts/gitlab-mr-analysis.prompt.md`
- [ ] `.apm/prompts/playwright-framework.prompt.md`
- [ ] `.apm/prompts/monthly-report.prompt.md`
- [ ] `.apm/prompts/azure-test-import.prompt.md`

## 🎯 How Teams Will Use Your Prompts

### Installation

```bash
apm install your-org/software-factory-prompts
```

### Running Prompts

```bash
# Generate test cases
apm run test-cases \
  --param requirements_source="docs/requirements.md" \
  --param project_code="SFAC"

# Impact analysis for release
apm run impact-analysis \
  --param jira_project_key="SFAC" \
  --param gitlab_project_id="456" \
  --param release_version="2.1.0"

# RCA on test failures
apm run rca-analysis \
  --param test_results_directory="./test-results/"
```

### Updating

```bash
apm update software-factory-prompts
```

## 📚 Documentation Files

- **APM_SETUP_GUIDE.md** - Complete setup and conversion guide
- **README.md** - Updated with APM installation instructions
- **PROMPT_INVENTORY.md** - Catalog of all 11 prompts
- **apm.yml** - Package configuration

## 🔧 Configured Scripts in apm.yml

| Script                 | Description                                  |
| ---------------------- | -------------------------------------------- |
| `test-cases`           | Generate manual test cases from requirements |
| `user-stories`         | Generate Azure DevOps user stories from FSD  |
| `jira-tests`           | Generate test cases from Jira stories        |
| `impact-analysis`      | Predict test maintenance needs for releases  |
| `rca-analysis`         | Root cause analysis on test failures         |
| `gitlab-mr`            | Analyze GitLab merge requests                |
| `playwright-framework` | Generate Playwright framework                |
| `monthly-report`       | Generate monthly activity reports            |
| `azure-import`         | Import tests to Azure DevOps                 |

## 🐛 Troubleshooting

### "apm: command not found"

```powershell
pip show apm-cli
python -m apm --version
```

### "No prompts discovered"

- Check files have `.prompt.md` extension
- Verify YAML frontmatter is valid
- Run `apm compile --verbose` for details

### "Compilation failed"

- Check YAML syntax in frontmatter
- Ensure required fields are present (description)
- Look for indentation errors

## 💡 Tips

- Keep original folder structure for documentation
- JSON config files can stay in original locations
- Use semantic versioning in apm.yml
- Test locally before pushing to GitHub
- Create release tags for stable versions

## 📞 Support

- **APM Documentation**: https://github.com/danielmeppiel/apm
- **AI-Native Development**: https://danielmeppiel.github.io/awesome-ai-native/
- **Issues**: Check APM_SETUP_GUIDE.md troubleshooting section

---

**Ready to Share!** Once you complete steps 1-8, your Software Factory prompts will be installable by any team with a single `apm install` command! 🚀
