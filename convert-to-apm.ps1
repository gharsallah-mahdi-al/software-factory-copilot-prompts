# APM Conversion Script for Software Factory Prompts
# This script copies prompt files to APM structure

Write-Host "🔄 Starting APM conversion..." -ForegroundColor Cyan

# Create .apm directory structure (already exists)
Write-Host "✅ Directory structure ready"

# Function to copy and notify
function Copy-PromptFile {
  param(
    [string]$Source,
    [string]$Destination,
    [string]$Name
  )
    
  if (Test-Path $Source) {
    Copy-Item $Source $Destination -Force
    Write-Host "✅ Copied: $Name" -ForegroundColor Green
  }
  else {
    Write-Host "⚠️  Not found: $Source" -ForegroundColor Yellow
  }
}

# Copy Impact Analysis
Copy-PromptFile `
  -Source "Impact_Analysis\prompt.md" `
  -Destination ".apm\prompts\impact-analysis.prompt.md" `
  -Name "Impact Analysis"

# Copy RCA Analysis  
Copy-PromptFile `
  -Source "Rca_Analysis\prompt_updated.md" `
  -Destination ".apm\prompts\rca-analysis.prompt.md" `
  -Name "RCA Analysis"

# Copy Test Generation
Copy-PromptFile `
  -Source "Manuel_Tests_Generation\test-case-generation\prompt.md" `
  -Destination ".apm\prompts\test-generation.prompt.md" `
  -Name "Test Case Generation"

# Copy User Story Generation
Copy-PromptFile `
  -Source "Manuel_Tests_Generation\user-story-generation\prompt.md" `
  -Destination ".apm\prompts\user-story-generation.prompt.md" `
  -Name "User Story Generation"

# Copy Jira Test Generation
Copy-PromptFile `
  -Source "Jira\test-generation-from-jira-stories\prompt.md" `
  -Destination ".apm\prompts\jira-test-generation.prompt.md" `
  -Name "Jira Test Generation"

# Copy GitLab MR Analysis
Copy-PromptFile `
  -Source "GitLab\merge-request-analysis\prompt.md" `
  -Destination ".apm\prompts\gitlab-mr-analysis.prompt.md" `
  -Name "GitLab MR Analysis"

# Copy Playwright Framework
Copy-PromptFile `
  -Source "Playwright\framework-generation\prompt.md" `
  -Destination ".apm\prompts\playwright-framework.prompt.md" `
  -Name "Playwright Framework"

# Copy Monthly Report
Copy-PromptFile `
  -Source "Reporting\monthly-activity-report\prompt.md" `
  -Destination ".apm\prompts\monthly-report.prompt.md" `
  -Name "Monthly Report"

# Copy Azure DevOps Test Import
Copy-PromptFile `
  -Source "Azure_DevOps\test-import\prompt.md" `
  -Destination ".apm\prompts\azure-test-import.prompt.md" `
  -Name "Azure DevOps Test Import"

Write-Host ""
Write-Host "✅ File copying complete!" -ForegroundColor Green
Write-Host ""
Write-Host "📝 Next Steps:" -ForegroundColor Cyan
Write-Host "1. Add YAML frontmatter to each .prompt.md file in .apm\prompts\"
Write-Host "   (See APM_SETUP_GUIDE.md for frontmatter templates)"
Write-Host ""
Write-Host "2. Test compilation:"
Write-Host "   apm compile --verbose"
Write-Host ""
Write-Host "3. List available scripts:"
Write-Host "   apm list"
Write-Host ""
Write-Host "4. Commit changes:"
Write-Host "   git add apm.yml .apm/"
Write-Host "   git commit -m 'feat: Add APM package structure'"
Write-Host "   git push"
Write-Host ""
Write-Host "📚 For detailed instructions, see: APM_SETUP_GUIDE.md" -ForegroundColor Yellow
