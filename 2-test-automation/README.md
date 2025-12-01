# 2. Test Automation

Build and review Playwright test automation frameworks, including:

- Framework generation and scaffolding
- Code review and quality assurance
- Best practices and patterns

## Contents

### 🏗️ playwright-framework

Generate complete Playwright test framework with pages, specs, and utilities structure.

- **Use when**: Starting a new Playwright project or need framework scaffolding
- **Script**: `playwright-framework`
- **Output**: Complete project structure with POM pattern
- **See**: [playwright-framework/README.md](./playwright-framework/README.md)

### 🔍 playwright-code-review

Review Playwright test code for quality, best practices, and improvements.

- **Use when**: You need to review existing Playwright tests or page objects
- **Script**: `playwright-code-review`
- **Key MCPs**: File access, workspace tools
- **Input**: Playwright test files (.ts, .js)
- **See**: [playwright-code-review/README.md](./playwright-code-review/README.md)

## Typical Workflow

```
Generated Tests (from 1-test-generation)
    ↓
Set up Framework (playwright-framework)
    ↓
Implement Tests
    ↓
Code Review (playwright-code-review)
    ↓
Continue to → 3-test-execution-analysis
```

## Framework Structure

The Playwright framework generator creates:

```
tests/
  ├── pages/          # Page Object Models
  ├── tests/          # Test specifications
  └── utils/          # Helper utilities
playwright.config.ts
package.json
```

## Next Steps

After automation setup:

- **[3-test-execution-analysis](../3-test-execution-analysis/)** - Analyze failures and predict impact
- **[5-integration-release](../5-integration-release/)** - Share tests across teams
