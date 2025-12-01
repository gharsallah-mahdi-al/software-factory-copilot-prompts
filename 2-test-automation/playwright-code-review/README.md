# Playwright Code Review Prompt (TypeScript)

> **Version**: 1.0.0  
> **Author**: TAF (Test Automation Factory)  
> **Last Updated**: November 2024  
> **Visibility**: Team

## 🎯 Overview

An advanced, adaptive code review agent specifically designed for **Playwright + TypeScript** test automation projects. This prompt provides structured, actionable code reviews for:

- **Page Object Model (POM)** classes
- **Test specification** files
- **Service classes** (API/Database layer)
- **Utility/Helper** modules

Each review generates a severity-prioritized checklist with specific improvements, optional inline comments, and automatically persists results as markdown artifacts.

---

## ✨ Key Features

### 🔍 Intelligent Classification

Automatically detects file type (Page Object, Spec, Service, or Utility) using heuristics:

- Analyzes class names, imports, and patterns
- Asks clarifying questions when ambiguous
- Validates classification with hidden comment markers

### 📊 Severity-Based Prioritization

Issues categorized by impact:

- **Critical**: Security risks, architecture flaws, race conditions
- **High**: Maintainability issues, brittle locators
- **Medium**: Style inconsistencies, moderate duplication
- **Low**: Documentation gaps, minor refactors

### 🛡️ Comprehensive Checklists

**Page Objects**: Locator strategy, method design, assertion placement, error handling  
**Specs**: AAA pattern, test structure, data isolation, assertion best practices  
**Services**: Query safety (SQL injection detection), API request structure, error handling, type safety  
**Utilities**: Pure functions, DRY principles, unit test coverage

### 💾 Automatic Review Persistence

By default, creates review artifacts in `reviews/<type>/` with:

- Structured file naming convention
- Timestamp suffixes for multiple reviews
- Inline display + file creation (unless explicitly disabled)

### 🎓 Professional Code Examples

Provides before/after code snippets with severity labels and actionable fix recommendations.

---

## 📋 Prerequisites

### Required Tools

- **VS Code** with GitHub Copilot extension
- **Playwright** test framework (TypeScript)
- **Node.js** (for TypeScript support)

### Project Structure

The prompt expects a Playwright TypeScript project with typical structure:

```
project/
├── pages/           # Page Object Model classes
├── tests/           # Test specifications
├── services/        # API/Database service classes
├── utils/           # Helper utilities
└── reviews/         # Generated review artifacts (auto-created)
```

### No MCP Required

This prompt does NOT require MCP servers - it works with file selections in VS Code.

---

## 🚀 Usage

### Method 1: Via GitHub Copilot Chat

1. **Open file** you want to review (or select specific code)
2. **Open Copilot Chat** (`Ctrl+Shift+I` or `Cmd+Shift+I`)
3. **Reference the prompt**:
   ```
   @workspace /file 2-test-automation/playwright-code-review/prompt.md
   ```
4. **Select code** to review (or entire file)
5. Review appears inline + saves to `reviews/` folder

### Method 2: Custom Prompt File

Copy `prompt.md` to your project:

```
.copilot/prompts/code-review.md
```

Use with Copilot Chat:

```
@workspace #file:code-review.md
```

---

## 📖 Usage Examples

### Example 1: Review a Page Object Class

**File**: `pages/LoginPage.ts`

**Copilot Chat**:

```
@workspace Review this Page Object using the Playwright code review prompt.
```

**Output**:

```markdown
<!-- type: page-object -->

### Review Summary

1. **Assertion Placement**

   - Finding: 2 methods contain expect() assertions (verifyLoginSuccess, checkErrorMessage).
   - Best Practice: Move assertions to test specs; return booleans or locators from POM methods.
   - Impact: Improves reusability and separation of concerns.

2. **Locator Strategy**
   - Finding: Dynamic locator constructed with string concatenation: `page.locator('#user-' + userId)`.
   - Best Practice: Use test-id attributes or parameterized locator functions.
   - Impact: Reduces brittleness against DOM changes.

### Actionable Improvements

- [1] (Critical) Remove expect() from verifyLoginSuccess() and checkErrorMessage() methods.
- [2] (High) Replace concatenated locator with test-id: `page.locator('[data-testid="user-' + userId + '"]')`.
- [3] (Medium) Add JSDoc to all public methods (5 missing).

### Additional Improvements

- Consider extracting common wait logic into base Page class.

**Next Step**: Would you like me to apply all of these improvements, or only a subset?
```

**Generated File**: `reviews/pages/LoginPage.review.md`

---

### Example 2: Review a Test Spec

**File**: `tests/checkout.spec.ts`

**Copilot Chat**:

```
@workspace Review this test spec using the code review prompt.
```

**Output**:

```markdown
<!-- type: spec -->

### Review Summary

1. **Timing / Wait Strategy**

   - Finding: 4 instances of page.waitForTimeout(2000) used for sequencing.
   - Best Practice: Replace with explicit waits like expect(locator).toBeVisible().
   - Impact: Reduces flakiness and test execution time.

2. **Test Structure**
   - Finding: Inline locator definitions repeated across 3 tests.
   - Best Practice: Move to Page Object or extract to shared fixture.
   - Impact: Improves maintainability and reduces duplication.

### Actionable Improvements

- [1] (High) Replace waitForTimeout with explicit waits (4 instances).
- [2] (Medium) Extract repeated locator `page.locator('.checkout-button')` to Page Object.
- [3] (Low) Add @testid tags to all test blocks for traceability.

**Next Step**: Would you like me to apply all of these improvements, or only a subset?
```

**Generated File**: `reviews/spec/checkout.spec.review.md`

---

### Example 3: Review a Service Class

**File**: `services/UserService.ts`

**Copilot Chat**:

```
@workspace Review this service class with the code review prompt.
```

**Output**:

```markdown
<!-- type: service -->

### Review Summary

1. **Query Safety & Structure (CRITICAL)**

   - Finding: String interpolation in SQL WHERE clause: `SELECT * FROM users WHERE id='${userId}'`.
   - Best Practice: Use parameterized queries to prevent SQL injection.
   - Impact: Eliminates critical security vulnerability.

2. **Error Handling**
   - Finding: Missing try/catch blocks around 3 async database calls.
   - Best Practice: Wrap all external calls with error handling.
   - Impact: Prevents unhandled promise rejections.

### Actionable Improvements

- [1] (Critical) Replace string interpolation with parameterized query for userId.
- [2] (High) Add try/catch blocks to getUserById(), createUser(), updateUser().
- [3] (Medium) Define TypeScript interface for User response structure.

**Next Step**: Would you like me to apply all of these improvements, or only a subset?
```

**Generated File**: `reviews/services/UserService.review.md`

---

## ⚙️ Configuration

### Review Output Location

By default, reviews are saved to:

```
reviews/
├── pages/      # Page Object reviews
├── spec/       # Test spec reviews
├── services/   # Service class reviews
└── utils/      # Utility reviews
```

### File Naming Convention

- `<filename>.review.md` - First review of the day
- `<filename>.review-YYYYMMDD-HHMM.md` - Subsequent reviews

### Disable File Creation

Add "inline only" to your request:

```
@workspace Review this code inline only (do not save file).
```

---

## 📐 Review Dimensions

### Page Object Classes

✅ Locator Strategy & Resilience  
✅ Method Design & Documentation  
✅ Separation of Concerns (No assertions in POM)  
✅ Error Handling & Logging  
✅ Reuse / DRY  
✅ Timing / Wait Strategy

### Test Specifications

✅ Test Structure (AAA pattern)  
✅ Readability / Story Flow  
✅ Assertions (web-first, auto-retrying)  
✅ Data / Test Isolation  
✅ Test ID / Traceability Tags  
✅ Parameterized Testing

### Service Classes

✅ API Request Structure & Efficiency  
✅ Query Safety (SQL injection prevention)  
✅ Response Handling & Type Safety  
✅ Error Handling & Logging  
✅ Method Design & Documentation  
✅ Security & Data Exposure

### Utilities

✅ Pure Functions (no side effects)  
✅ Type Annotations & JSDoc  
✅ DRY Principles  
✅ Unit Test Coverage  
✅ Complexity / SRP

---

## 🛡️ Guardrails

The prompt includes built-in protections:

- **Too Small**: Rejects trivial selections (<10 lines)
- **Ambiguous Type**: Asks clarifying questions instead of guessing
- **Generated Code**: Warns before suggesting changes to auto-generated files
- **No Issues**: Provides concise response with minimal suggestions

---

## 🎯 Best Practices

### 1. Review Early and Often

Run reviews during development, not just before merging:

```bash
# After creating Page Object
# Use Copilot Chat: Open file, then @workspace /file 2-test-automation/playwright-code-review/prompt.md

# After writing tests
# Use Copilot Chat: Open file, then @workspace /file 2-test-automation/playwright-code-review/prompt.md

# Before committing
# Use Copilot Chat: Open file, then @workspace /file 2-test-automation/playwright-code-review/prompt.md
```

### 2. Review Entire Files

For comprehensive analysis, review complete files rather than small selections.

### 3. Address Critical Issues First

The prompt prioritizes by severity - focus on Critical and High issues first.

### 4. Apply Fixes Incrementally

After review, ask Copilot to apply specific numbered improvements:

```
@workspace Apply improvements [1], [2], and [3] from the review.
```

### 5. Track Review History

Review artifacts in `reviews/` folder provide audit trail and learning resource.

---

## 🔧 Customization

### Team-Specific Standards

To incorporate your team's coding standards:

1. **Add Context Files**: Place team standards in `.copilot/context/`

   ```
   .copilot/context/
   ├── coding-standards.md
   ├── test-naming-conventions.md
   └── locator-strategy-guide.md
   ```

2. **Reference in Reviews**: Copilot will automatically use context files

3. **Custom Checklist Items**: Edit `prompt.md` to add team-specific checks

### Adjust Severity Levels

Edit the severity definitions in `prompt.md`:

```markdown
- Critical: [your team's critical definition]
- High: [your team's high definition]
  ...
```

### Change Output Location

Modify the file path logic in the prompt's "Review Output Storage Rules" section.

---

## 📊 Output Format

Every review follows this structure:

```markdown
<!-- type: <page-object|spec|service|utility> -->

### Review Summary

1. **Category Name**
   - Finding: [factual observation]
   - Best Practice: [recommended approach]
   - Impact: [why it matters]

### Actionable Improvements

- [1] (Severity) [Imperative verb] specific change description.
- [2] (Severity) [Imperative verb] specific change description.

### Additional Improvements

- [Optional items outside predefined checklist]

### Optional Inline Comments

[Compact diff-style blocks for 1-5 specific lines]

**Next Step**: Would you like me to apply all of these improvements, or only a subset?
```

---

## 🐛 Troubleshooting

### "Too small for meaningful review"

**Cause**: Selected code is < 10 lines  
**Solution**: Select larger code block or entire file

### Review doesn't classify correctly

**Cause**: Ambiguous file structure  
**Solution**: Check hidden comment `<!-- type: ... -->` and clarify if needed

### No review file created

**Cause**: User requested "inline only"  
**Solution**: Remove "inline only" from request, or check `reviews/` folder permissions

### Review is too generic

**Cause**: Missing file context  
**Solution**: Ensure entire file is visible/selected, provide more code context

---

## 💡 Tips for Maximum Value

1. **Review Before Pull Requests**: Catch issues before peer review
2. **Review New Code Daily**: Build quality in incrementally
3. **Learn from Patterns**: Study review artifacts to identify common mistakes
4. **Combine with Linters**: This review complements (not replaces) ESLint/Prettier
5. **Share Reviews**: Use review artifacts for team learning sessions

---

## 🚫 What This Prompt Does NOT Do

- ❌ Execute tests or measure performance
- ❌ Refactor code directly (unless explicitly requested after review)
- ❌ Replace ESLint, Prettier, or other linters
- ❌ Fabricate test results or measurements
- ❌ Recommend dependencies not already in project (unless prefaced with "Optional")

---

## 📚 Related Resources

- [Playwright Best Practices](https://playwright.dev/docs/best-practices)
- [TypeScript Testing Patterns](https://www.typescriptlang.org/docs/handbook/testing.html)
- [Page Object Model Guide](https://playwright.dev/docs/pom)
- [Playwright Locators](https://playwright.dev/docs/locators)

---

## 🤝 Contributing

Found an issue pattern not covered? Want to add a checklist item?

1. Open an issue in the repository
2. Describe the pattern and suggested check
3. Provide before/after code examples
4. Indicate severity level

---

## 📞 Support

- **Questions**: Contact Test Automation Factory team
- **Issues**: Open issue on GitHub
- **Documentation**: See main [README.md](../../README.md)

---

**Prompt Maintained By**: Test Automation Factory (TAF)  
**License**: Internal Use - Software Factory Team  
**Version History**:

- v1.0.0 (Nov 2024): Initial release with 4-type classification and severity-based prioritization
