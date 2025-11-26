---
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

﻿# Playwright Test Automation Framework Generation Prompt

## Context
You are a Playwright automation engineer creating a complete test automation framework using TypeScript. This includes Page Object Models (POMs), test specifications, configuration management, and utility functions.

## ⭐ CRITICAL WORKFLOW - Follow This Order

**MANDATORY SEQUENCE** - Do not skip or reorder steps:

1. **📋 Read Test Scenario** - Understand what needs to be automated
2. **🌿 Create Feature Branch** - Set up git branch for the work
3. **🔍 Exploratory Testing (MCP)** - Use Playwright MCP server to manually execute the scenario and document selectors
4. **💻 Generate Code** - Write framework files based on MCP findings
5. **🧪 Run Tests** - Execute tests in headed mode
6. **📊 Generate Report** - Show HTML test report
7. **📝 Update Documentation** - Ask user about README/API docs
8. **🚀 Commit & Push** - Ask user about git workflow

**Why This Order?**
- Creating branch first isolates exploratory work
- Exploratory testing PREVENTS selector issues before coding
- Reduces debugging time by 80%+
- Ensures correct implementation on first attempt
- Documents application-specific patterns early

---

## Objective

Generate a complete, production-ready test automation framework with:
- **Page Objects** - Reusable page interaction classes
- **Test Specs** - Well-structured test files
- **Configuration** - Centralized app and test settings
- **Utilities** - Helper functions and test data generators

**Note**: Test scenarios will be provided in a separate file. The framework should be flexible and adaptable to any application under test.

## Folder Structure

```
project-root/
├── pages/              # Page Object Model classes
├── tests/              # Test specification files
├── config/             # Configuration files (app settings, test settings)
├── utils/              # Utility functions and helpers
├── models/             # Data models and TypeScript interfaces (optional)
└── fixtures/           # Custom Playwright fixtures (optional but recommended)
```

## Implementation Rules

### Page Objects (`pages/` folder)

Follow the **Page Object Checklist** strictly:

**Locator Strategy:**
- All Playwright `Locator` objects must be declared as `readonly` class-level properties
- Use meaningful, scoped, and stable selectors (prefer `getByRole`, `getByTestId`, `getByLabel`)
- Avoid problematic patterns:
  - Dynamic/random IDs (e.g., `id-45859`)
  - Overly generic selectors (e.g., `div`, `nth-child`)
- Complex locators should use `.describe()` for clarity

**Method Design:**
- Each method must have complete JSDoc documentation with `@param` and `@returns`
- Use consistent camelCase naming
- Follow Single Responsibility Principle
- All asynchronous operations must use `async/await` correctly
- Keep methods focused on single UI interactions

**Note:** Do NOT use `@test.step()` decorators in page objects. The `test.step()` function should only be used within test specifications to wrap test actions and assertions.

**Logging & Separation of Concerns:**
- Use project logger instead of console methods
- NO assertions in page objects
- NO hardcoded test data in page objects
- NO mixing UI actions with business logic
- NO `page.waitForTimeout()` usage
- Page objects must properly inject Playwright Page
- Focus solely on UI interactions

### Test Specs (`tests/` folder)

Follow the **Spec Checklist** strictly:

**Test Structure:**
- Follow AAA pattern: Arrange, Act, Assert
- Wrap each interaction/assertion in a `test.step("...")` block within the test
  - Each step should contain only ONE action or assertion
  - Example: `await test.step('Click login button', async () => { await loginPage.clickLogin(); });`
- Each test must include:
  - Meaningful, descriptive title
  - `@testid=...` tag for traceability
  - At least one `expect` assertion
- Avoid logic inside tests (no `if`, `for`, `while`) unless data-driven
- Use `beforeEach` for setup actions
- Group related tests under `test.describe()` block
- Use parameterized testing for similar scenarios with different data
- Use test tags (`@smoke`, `@regression`, `@critical`) for filtering

**Code Quality:**
- Use auto-retrying web-first assertions
- Write readable assertions:
  ```ts
  const actualValue = await page.getActualValue();
  const expectedValue = testData.expectedValue;
  expect(actualValue, `Expected ${expectedValue}, got ${actualValue}`).toBe(expectedValue);
  ```
- Use descriptive test and step titles
- Use auto-waiting mechanisms (NO hard-coded waits)
- Implement clean state management in `beforeEach` hooks
- NO `waitForTimeout()` or hard sleeps
- NO hardcoded data (use test data from config/utils)

**File Organization:**
- Start with `import { test, expect } from '@playwright/test';`
- Name files: `<feature-or-page>.spec.ts`
- Use custom fixtures for page objects and test data injection
- One test file per major feature/page

### Config Files (`config/` folder)

Store all configuration in this folder:
- Application URLs and endpoints
- User credentials (using environment variables)
- Test environment settings
- Browser configurations
- Timeout settings
- Test data defaults
- Expected messages and constants

**Key Principles**:
- Use static readonly properties for configuration
- Group related settings together logically
- Use environment variables for sensitive data with default fallbacks
- Provide TypeScript interfaces for type safety
- Include helper methods for common operations
- NO hardcoded secrets or credentials in code

### Utils (`utils/` folder)

Follow the **Utils Checklist** strictly:

**General Principles:**
- Write all utility functions to be pure, reusable, and side-effect free
- NO UI-specific logic or test framework dependencies
- Use full type annotations and JSDoc for all exported functions
- Structure helpers logically by domain or feature
- Do NOT duplicate features from libraries like `lodash` or `date-fns`
- Externalize constants (no hardcoding)
- Never hardcode test data, secrets, or credentials
- Apply DRY principle
- For async utilities, use `async/await` and handle errors
- Use centralized logger utility for logging

**Test Data Generation:**
- Use `@faker-js/faker` library for generating test data
- Create utility functions that return random data for common fields (names, emails, phone numbers, addresses, dates, etc.)
- Keep data generation functions pure and reusable
- Support different formats and locales where applicable

## Required Libraries

- `@playwright/test` - Core testing framework
- `@faker-js/faker` - Test data generation

## Class Types & Their Rules

### 1. Page Object Classes (POM)

**Purpose**: Encapsulate page-specific UI interactions and element locators

**Checklist Compliance**: Page Object Checklist

**Key Rules**:
- All locators must be `readonly` and class-level properties
- Use stable selectors (prefer `getByRole`, `getByTestId`, `getByLabel` over CSS/XPath)
- NO assertions in page objects
- NO hardcoded test data in page objects
- NO `page.waitForTimeout()` usage
- Every method needs JSDoc documentation with `@param` and `@returns`
- Each method should use `@step("...")` annotation for clear tracing
- Methods return promises (use `async/await`)
- Focus solely on UI interactions, no business logic
- Use consistent camelCase naming
- Follow Single Responsibility Principle

---

### 2. Test Specification Classes

**Purpose**: Define test scenarios with clear steps and assertions

**Checklist Compliance**: Spec Checklist

**Key Rules**:
- Follow AAA pattern (Arrange, Act, Assert)
- Use `test.step()` for each action/assertion (one action per step)
- Include `@testid` tag for traceability
- Use test tags (`@smoke`, `@regression`, `@critical`) for filtering
- NO hardcoded data - use config/utils
- NO logic (`if`, `for`, `while`) unless data-driven
- Use web-first auto-retrying assertions
- Clean state management in `beforeEach` hooks
- Descriptive test and step titles
- Group related tests under `test.describe()` block
- One test file per major feature/page
- Use parameterized testing for similar scenarios with different data

---

### 3. Configuration Classes

**Purpose**: Centralize all application and test settings

**Key Rules**:
- Use static readonly properties for immutable configuration
- Group related settings together (URLs, users, timeouts, messages, test data)
- Use environment variables for sensitive data with sensible defaults
- Provide default values for all configuration
- Use TypeScript interfaces for type safety
- Include helper methods for common operations (e.g., `getFullUrl()`)
- NO hardcoded secrets or credentials
- Document all configuration options with comments
- Support multiple environments (dev, staging, prod) if applicable

---

### 4. Utility Classes/Functions

**Purpose**: Provide reusable helper functions and test data generation

**Checklist Compliance**: Utils Checklist

**Key Rules**:
- Write pure, side-effect free functions
- NO UI-specific logic or test framework dependencies (page, expect)
- Full TypeScript typing with JSDoc for all exported functions
- Group utilities by domain/feature (TestDataUtils, DateUtils, StringUtils, ValidationUtils)
- Use Faker for test data generation (names, emails, phones, addresses, etc.)
- Use existing libraries (lodash, date-fns) instead of reimplementing common functionality
- Externalize all constants - NO hardcoded values
- Handle errors appropriately in async utilities
- Static class methods or exported functions pattern
- Apply DRY principle throughout

**Common Utility Categories**:
- Test Data Generation (using Faker)
- Date/Time manipulation
- String manipulation and formatting
- Validation helpers (email, phone, URL, etc.)
- File operations (if needed)
- API helpers (if needed for test setup)

---

### 5. Fixture Classes (Optional but Recommended)

**Purpose**: Custom fixtures for dependency injection

**Key Rules**:
- Define custom fixtures for common dependencies (page objects, test data, config)
- Use TypeScript types for fixture definitions
- Inject page objects, test data, and configuration
- Clean up resources after use in fixture teardown
- Export both `test` and `expect` from fixtures file
- Fixtures should simplify test setup and reduce boilerplate

---

### 6. Model/Interface Classes

**Purpose**: Define data structures and types

**Key Rules**:
- Define clear interfaces for all data structures
- Use enums for fixed sets of values
- Add JSDoc comments to describe purpose
- Export all types for reuse across the framework
- Keep models focused and single-purpose
- Use optional properties (`?`) where appropriate
- Group related models together logically

---

## Deliverables

Create the following file structure based on the test scenario provided:

### Pages Folder
- `pages/BasePage.ts` - Base page class with common methods (optional)
- Page Object Model classes for each page in the test scenario
- `pages/index.ts` - Export all page objects

### Tests Folder
- Test specification files covering all test scenarios
- Organize by feature or page
- Include appropriate test tags (@smoke, @regression, @critical, etc.)

### Config Folder
- `config/app.config.ts` - Application configuration (URLs, users, messages, timeouts)
- `config/test.config.ts` - Test execution configuration (optional)
- `config/index.ts` - Export all configs

### Utils Folder
- `utils/test-data.utils.ts` - Test data generators using Faker
- `utils/date.utils.ts` - Date manipulation utilities (if needed)
- `utils/string.utils.ts` - String manipulation utilities (if needed)
- `utils/validation.utils.ts` - Validation helper functions (if needed)
- `utils/index.ts` - Export all utilities

### Models Folder (Optional)
- Interface and type definitions for domain models
- `models/index.ts` - Export all models

### Fixtures Folder (Optional but Recommended)
- `fixtures/test.fixtures.ts` - Custom test fixtures for dependency injection
- `fixtures/index.ts` - Export fixtures

## Important Notes

1. **NO documentation files** should be generated automatically - always ask user first before creating/updating README or generating JSDoc
2. **Test scenarios** will be provided in a separate file - read and implement them carefully
3. Follow all checklist rules strictly
4. Use stable selectors (prefer `data-test` attributes, `getByRole`, `getByTestId`, `getByLabel`)
5. Implement proper error handling
6. Use TypeScript strict mode
7. All page object methods must return promises
8. Use proper typing for all parameters and return values
9. Implement clean, maintainable, production-ready code
10. **CRITICAL**: After creating package.json, always run `npx playwright install` to download browser binaries
11. **Branch Workflow**: Always create a feature branch before code generation and ask user about committing/pushing after successful test execution
12. **Pipeline Integration**: Generated code should be pushed to feature branch for CI/CD pipeline execution
13. **Adaptability**: Framework should be flexible to work with any web application, not hardcoded to specific apps
14. **Documentation**: Always ask about README and JSDoc updates before committing code
15. **Exploratory Testing**: ALWAYS use Playwright MCP server to explore the application and verify selectors BEFORE writing any code

## Pre-Generation Setup

### Step 0: Branch Creation (FIRST STEP) ⭐

**BEFORE any exploratory testing or code generation**, create a new feature branch:

### Branch Naming Convention
- Pattern: `demo-DDMMYYYY`
- Example: `demo-08102025`
- If branch exists, append incremental counter: `demo-08102025-01`, `demo-08102025-02`, etc.

### Branch Creation Steps

1. **Check if branch exists**:
   ```bash
   git rev-parse --verify demo-08102025 2>/dev/null
   ```

2. **If branch exists, find next available number**:
   ```bash
   # Check demo-08102025-01, demo-08102025-02, etc.
   git branch --list "demo-08102025*"
   ```

3. **Create and switch to new branch**:
   ```bash
   git checkout -b demo-08102025
   # or with counter if needed
   git checkout -b demo-08102025-01
   ```

4. **Verify branch creation**:
   ```bash
   git branch --show-current
   ```

### What to Check:
- [ ] New branch created successfully
- [ ] Currently on the new feature branch (not main/master)
- [ ] Branch name follows the pattern: `demo-DDMMYYYY` or `demo-DDMMYYYY-##`
- [ ] Ready to proceed with exploratory testing

**Only after successful branch creation should you proceed with exploratory testing.**

---

### Step 1: Exploratory Testing with Playwright MCP Server (CRITICAL) ⭐

**AFTER creating the feature branch**, explore the application using Playwright MCP server to:
1. Understand the actual page structure and elements
2. Verify correct selectors and data-test attributes
3. Identify potential issues or edge cases
4. Validate the test scenario can be executed manually

#### Exploratory Testing Process:

1. **Navigate to the application**:
   ```
   Use mcp_playwright_browser_navigate to open the application URL
   ```

2. **Take snapshots at each step**:
   ```
   Use mcp_playwright_browser_snapshot to capture page structure
   ```

3. **Execute the test scenario manually**:
   - Follow each step from the provided test scenario
   - Use MCP browser tools to interact with elements
   - Document actual selectors (data-test attributes, roles, labels)
   - Note any deviations from expected behavior
   - Take screenshots if needed

4. **Document findings**:
   - **Correct selectors**: List all data-test attributes and element identifiers
   - **Page structure**: Note how elements are organized
   - **Edge cases**: Any special conditions or unusual behavior
   - **Known issues**: Document any application-specific quirks

5. **Verify critical elements**:
   - Login form fields and buttons
   - Product listings and add-to-cart buttons
   - Cart page structure and elements
   - Checkout form fields
   - Success/error messages

#### What to Document:

Create a mental or written note of:
- ✅ All `data-test` attributes found on the page
- ✅ Alternative selectors if data-test not available (role, label, text)
- ✅ Element hierarchy and relationships
- ✅ Dynamic elements that may change (IDs, classes)
- ✅ Application-specific patterns (e.g., <YOUR_APPLICATION> uses `inventory-item` for cart items)
- ✅ Any selector differences between pages (e.g., inventory vs cart)

#### Example Exploration:

```
Step 1: Navigate to https://www.<YOUR_APPLICATION>.com/
  → Document: Login form has [data-test="username"], [data-test="password"], [data-test="login-button"]

Step 2: Login with credentials
  → Fill [data-test="username"] with "<YOUR_USERNAME>"
  → Fill [data-test="password"] with "<YOUR_PASSWORD>"
  → Click [data-test="login-button"]
  → Document: Successful login navigates to inventory page

Step 3: Add product to cart
  → Document: Products use [data-test="inventory-item"]
  → Document: Add button uses [data-test="add-to-cart-sauce-labs-backpack"]
  → Document: Cart badge uses [data-test="shopping-cart-badge"]

Step 4: Open cart
  → Click [data-test="shopping-cart-link"]
  → Document: ⚠️ IMPORTANT - Cart items use [data-test="inventory-item"], NOT [data-test="cart-item"]
  → Document: Checkout button uses [data-test="checkout"]

... continue for all steps
```

#### Benefits of Exploratory Testing:

- ✅ **Prevents selector issues** - Know correct selectors before writing code
- ✅ **Catches application quirks** - Discover edge cases early
- ✅ **Validates test scenario** - Ensure scenario is actually executable
- ✅ **Reduces debugging time** - No need to fix selectors after code generation
- ✅ **Improves code quality** - Write correct code the first time

#### Checklist:

- [ ] Feature branch created and checked out
- [ ] Application explored using Playwright MCP server
- [ ] All test scenario steps executed manually
- [ ] All selectors documented (data-test, role, label)
- [ ] Page structures understood
- [ ] Application-specific patterns identified
- [ ] Edge cases and quirks noted
- [ ] Ready to proceed with code generation

**Only after completing exploratory testing should you proceed with code generation.**

---

## Code Generation Process

After completing branch creation and exploratory testing, proceed with generating the framework files based on documented findings.

## Test Execution & Verification Process

After generating all files, you MUST follow this execution process:

### Step 0: Install Dependencies and Browsers (CRITICAL) if not already installed
```bash
npm install
npx playwright install chromium
```

**Purpose**: 
- Install all Node.js dependencies
- Download Playwright browser binaries (browsers are NOT included in npm packages)

**What to Check**:
- [ ] All dependencies installed successfully
- [ ] Chromium browser binary downloaded
- [ ] No installation errors

### Step 1: Run Tests in Headed Mode with Chromium (REQUIRED)
```bash
npx playwright test tests/ --project=chromium --headed
```

**Purpose**: 
- Visually verify each test step is executing correctly in real-time
- See the browser actions and page transitions
- Validate test flow and timing
- Ensure all interactions work as expected
- Catch any visual or functional issues immediately

**What to Check**:
- [ ] Browser opens and is visible
- [ ] All tests are discovered and executed
- [ ] Tests run without errors
- [ ] Each test.step() executes in correct order
- [ ] Page transitions happen smoothly
- [ ] Assertions pass successfully
- [ ] No timeout errors or unexpected behavior
- [ ] Test completes with success message

### Step 2: Run Full Test Suite (Optional - for CI/CD validation)
```bash
npx playwright test tests/
```

**Purpose**: Execute all tests in headless mode to verify stability

### Step 3: Generate HTML Report
```bash
npx playwright show-report
```

**Purpose**: 
- Review detailed test execution results
- Check test duration and performance
- Analyze any failures with screenshots/videos
- Verify test coverage

### Step 4: Verification Checklist

Before considering the implementation complete, verify:

- [ ] **All tests pass** in headed/headless mode
- [ ] **No flaky tests** (run tests 2-3 times to confirm)
- [ ] **HTML report generated** successfully
- [ ] **Screenshots/videos** captured for failing tests (if any)
- [ ] **Test execution time** is reasonable (not too slow)
- [ ] **All test steps** are visible in the report
- [ ] **Assertions are meaningful** with proper error messages
- [ ] **No console errors** during test execution
- [ ] **Selectors are stable** (no random failures)

### Step 5: Display Results

After successful execution, provide:

1. **Test Summary**:
   ```
   ✅ Total Tests: X
   ✅ Passed: X
   ❌ Failed: X (if any)
   ⏱️  Duration: X seconds
   ```

2. **HTML Report Screenshot** or summary of key metrics

3. **Any Issues Found** and how they were resolved

4. **Final Status**: "All tests passing and framework ready for use"

### Step 6: README and Documentation Update (IMPORTANT)

**After all tests pass successfully and BEFORE committing**, you MUST ask the user about documentation:

---

**"All tests are passing successfully! ✅**

**Before committing, would you like to update project documentation?**

**Documentation Options:**

1. **Update README.md** - Update or create README with:
   - Project overview and purpose
   - Framework architecture and folder structure
   - Installation and setup instructions
   - Running tests (all available commands)
   - Configuration guide
   - Test scenarios covered
   - CI/CD integration notes
   - Troubleshooting section

2. **Generate JSDoc Documentation** - Create API documentation for:
   - All page objects with method descriptions
   - Utility functions and helpers
   - Configuration classes
   - Custom fixtures
   - Type definitions and interfaces
   - Generated as HTML in `docs/` folder

**Choose one:**
- **Both** - Update README and generate JSDoc
- **README only** - Update project README
- **JSDoc only** - Generate API documentation
- **Skip** - Proceed without documentation updates

**What would you like to do?**"

---

### If User Chooses "Both" or "README only":

**README Update Guidelines:**
1. **Check existing README**: Read current `README.md` if it exists
2. **Generate/Update sections**:
   ```markdown
   # [Project Name] - Playwright Test Automation Framework
   
   ## Overview
   Brief description of the project and its purpose
   
   ## Framework Architecture
   - Page Object Model (POM) pattern
   - Custom fixtures for dependency injection
   - Configuration management with environment variables
   - Test data generation using Faker
   - TypeScript with strict type checking
   
   ## Folder Structure
   ```
   project-root/
   ├── pages/              # Page Object Model classes
   ├── tests/              # Test specification files
   ├── config/             # Configuration files
   ├── utils/              # Utility functions and helpers
   ├── fixtures/           # Custom Playwright fixtures
   └── models/             # TypeScript interfaces (optional)
   ```
   
   ## Prerequisites
   - Node.js (version X.X or higher)
   - npm or yarn
   
   ## Installation
   ```bash
   # Install dependencies
   npm install
   
   # Install Playwright browsers
   npx playwright install chromium
   ```
   
   ## Configuration
   Environment variables (create `.env` file):
   ```
   BASE_URL=https://www.example.com
   <YOUR_USERNAME>=your_username
   USER_PASSWORD=your_password
   ```
   
   ## Running Tests
   ```bash
   # Run all tests
   npm test
   
   # Run tests in headed mode
   npm run test:headed
   
   # Run tests in UI mode
   npm run test:ui
   
   # Run tests by tag
   npm run test:smoke
   npm run test:regression
   
   # Run specific test file
   npx playwright test tests/specific-test.spec.ts
   
   # Generate and view HTML report
   npm run report
   ```
   
   ## Test Scenarios
   List of implemented test scenarios:
   1. [Test Scenario 1] - Description
   2. [Test Scenario 2] - Description
   
   ## Framework Features
   - ✅ Page Object Model for maintainable code
   - ✅ Custom fixtures for clean test setup
   - ✅ Test data generation with Faker
   - ✅ Configuration management
   - ✅ Test tagging (@smoke, @regression, @critical)
   - ✅ HTML reporting with traces and screenshots
   - ✅ TypeScript support with strict typing
   
   ## CI/CD Integration
   Instructions for running tests in CI/CD pipeline
   
   ## Troubleshooting
   Common issues and solutions
   
   ## Contributing
   Guidelines for contributing to the project
   ```

3. **Preserve existing content**: Keep any custom sections from existing README
4. **Update only outdated sections**: Don't overwrite user-customized content
5. **Add new sections**: If they don't exist

### If User Chooses "Both" or "JSDoc only":

**JSDoc Generation Guidelines:**
1. **Install JSDoc** (if not already installed):
   ```bash
   npm install --save-dev jsdoc
   ```

2. **Create JSDoc configuration** (`jsdoc.conf.json`):
   ```json
   {
     "source": {
       "include": ["pages", "utils", "config", "fixtures", "models"],
       "includePattern": ".+\\.ts$",
       "excludePattern": "(node_modules|docs)"
     },
     "opts": {
       "destination": "./docs",
       "recurse": true,
       "readme": "./README.md",
       "template": "node_modules/docdash"
     },
     "plugins": ["plugins/markdown", "node_modules/jsdoc-plugin-typescript"],
     "templates": {
       "cleverLinks": true,
       "monospaceLinks": true
     }
   }
   ```

3. **Add npm script to package.json**:
   ```json
   "scripts": {
     "docs": "jsdoc -c jsdoc.conf.json",
     "docs:serve": "npm run docs && npx http-server ./docs -o"
   }
   ```

4. **Generate documentation**:
   ```bash
   npm run docs
   ```

5. **Verify output**:
   - Check `docs/` folder is created
   - Verify all classes and methods are documented
   - Open `docs/index.html` in browser to review

6. **Update .gitignore** (if needed):
   ```
   # Documentation
   /docs/
   ```

### If User Chooses "Skip":

Proceed directly to Step 7 (Git workflow)

---

### Step 7: Post-Execution Git Workflow (Pipeline Integration)

**After documentation is updated (or skipped)**, you MUST ask the user:

---

**"Documentation updated successfully! ✅** (or "Proceeding without documentation updates...")

**Would you like to commit and push your changes to the feature branch for pipeline execution?**

**This will:**
- Commit all generated framework files to your feature branch (`demo-DDMMYYYY`)
- Push the branch to the remote repository
- Trigger the CI/CD pipeline to run tests automatically
- Allow you to create a merge request if needed

**Options:**
1. **Yes, commit and push** - Stage, commit, and push changes to remote
2. **No, I'll do it manually later** - Keep changes local for now
3. **Just commit locally** - Commit without pushing to remote

**What would you like to do?**"

---

### If User Chooses "Yes, commit and push":

1. **Stage all changes**:
   ```bash
   git add .
   ```

2. **Commit with descriptive message**:
   ```bash
   git commit -m "feat: Add Playwright test automation framework for <YOUR_APPLICATION>
   
   - Implemented Page Object Model (POM) for all pages
   - Created test specification with 9 test steps
   - Added configuration management (app.config, test.config)
   - Implemented utility classes (test data generation with Faker)
   - Created data models and interfaces
   - Updated README.md with framework documentation (if applicable)
   - Generated JSDoc API documentation (if applicable)
   - All tests passing in UI mode and headless mode
   - Framework ready for CI/CD pipeline integration"
   ```
   
   **Note**: Adjust commit message based on what was actually generated/updated.

3. **Push to remote repository**:
   ```bash
   git push -u origin demo-07102025
   # or with counter
   git push -u origin demo-07102025-01
   ```

4. **Verify push success**:
   ```bash
   git status
   ```

5. **Provide merge request link** (if applicable):
   ```
   🎉 Changes pushed successfully!
   
   Branch: demo-07102025
   Remote: origin/demo-07102025
   
   Next steps:
   - Pipeline will run tests automatically
   - Create a merge request to merge into main/master
   - Review pipeline results before merging
   
   Create merge request:
   [GitLab/GitHub URL to create MR]
   ```

### If User Chooses "Just commit locally":

1. **Stage and commit**:
   ```bash
   git add .
   git commit -m "feat: Add Playwright test automation framework for <YOUR_APPLICATION>
   
   - Implemented Page Object Model (POM) for all pages
   - Created test specification with 9 test steps
   - Added configuration management (app.config, test.config)
   - Implemented utility classes (test data generation with Faker)
   - Created data models and interfaces
   - Updated README.md with framework documentation (if applicable)
   - Generated JSDoc API documentation (if applicable)
   - All tests passing in UI mode and headless mode"
   ```
   
   **Note**: Adjust commit message based on what was actually generated/updated.

2. **Confirm commit**:
   ```bash
   git log -1 --oneline
   ```

### If User Chooses "No, I'll do it manually later":

**Provide instructions**:
```
✅ Framework is ready and all tests are passing!

When you're ready to commit and push, run:

# Stage all changes
git add .

# Commit with a descriptive message
git commit -m "feat: Add Playwright test automation framework"

# Push to remote
git push -u origin demo-07102025

# Create merge request from your Git platform
```

### Post-Push Verification Checklist:

- [ ] All files committed to feature branch
- [ ] Branch pushed to remote repository
- [ ] Pipeline triggered (if CI/CD configured)
- [ ] No conflicts with main/master branch
- [ ] Merge request can be created (if desired)
- [ ] Tests will run in pipeline environment

## Execution Commands Reference

```bash
# Install dependencies (if not already installed)
npm install --save-dev @playwright/test @faker-js/faker

# ⭐ CRITICAL: Install Playwright browsers (MUST run after npm install)
npx playwright install chromium
# or install all browsers
npx playwright install

# Run tests in UI mode (interactive)
npx playwright test --ui

# Run specific test file in UI mode
npx playwright test tests/<YOUR_APPLICATION>-purchase.spec.ts --ui

# Run tests in headed mode (visible browser)
npx playwright test --headed

# Run tests with specific browser
npx playwright test --project=chromium
npx playwright test --project=firefox
npx playwright test --project=webkit

# Run tests with tags
npx playwright test --grep @smoke
npx playwright test --grep @regression
npx playwright test --grep "@smoke.*@critical"

# Run tests in debug mode
npx playwright test --debug

# Generate and show HTML report
npx playwright test
npx playwright show-report

# Run tests with retries
npx playwright test --retries=2

# Run tests in parallel
npx playwright test --workers=4

# Update snapshots (if using visual regression)
npx playwright test --update-snapshots
```

## Troubleshooting Common Issues

### Issue: Tests fail with "Locator not found"
**Solution**: 
- **PRIMARY**: Use Playwright MCP server to explore the application BEFORE writing code
- Verify selectors are correct for the application using MCP browser snapshot
- Check if page has fully loaded before interaction
- Use proper wait strategies (web-first assertions handle this automatically)
- Consider using more specific or stable locators
- Document actual selectors during exploratory testing phase

### Issue: Tests are flaky
**Solution**:
- Remove any `waitForTimeout()` calls - use web-first assertions instead
- Ensure proper page state before actions
- Check for race conditions in async operations
- Verify selectors are stable and not affected by dynamic content
- Use MCP server to understand element behavior before implementing

### Issue: Wrong selectors used in page objects
**Solution**:
- **ROOT CAUSE**: Skipping exploratory testing phase
- **PREVENTION**: Always use Playwright MCP server to verify selectors before coding
- Document all data-test attributes during MCP exploration
- Test each interaction manually via MCP browser tools
- Create a selector reference document from MCP findings

### Issue: Tests are too slow
**Solution**:
- Review and remove unnecessary waits
- Optimize page object methods
- Use parallel execution with workers
- Consider running tests in headless mode for CI/CD

### Issue: HTML report not generated
**Solution**:
- Verify Playwright is properly installed
- Check playwright.config.ts has reporter configured
- Run tests first, then generate report with `npx playwright show-report`

## Example Usage Patterns (Reference Only)

These patterns illustrate the concepts - adapt them to your specific test scenarios:

**Pattern 1: Basic Test Structure**
- Import necessary page objects, config, and utilities
- Use `test.describe()` to group related tests
- Implement `beforeEach` for common setup
- Wrap each action/assertion in `test.step()`
- Include test tags for filtering

**Pattern 2: Using Custom Fixtures**
- Import custom fixtures with pre-configured page objects and test data
- Access injected dependencies directly in test parameters
- Reduces boilerplate in test files
- Ensures consistent setup across tests

**Pattern 3: Data-Driven Testing**
- Define array of test data with expected outcomes
- Use `forEach` or similar to iterate and create parameterized tests
- Each iteration creates a separate test case
- Useful for testing same workflow with different inputs

**Pattern 4: Multiple Utility Usage**
- Import multiple utility classes as needed
- Generate test data using Faker-based utilities
- Validate data before using in tests
- Keep test data generation separate from test logic

## Success Criteria

### Page Objects (POM)
- [ ] All page objects follow the POM checklist completely
- [ ] All locators are `readonly` and class-level
- [ ] Every method has JSDoc + @step annotation
- [ ] No assertions, no hardcoded data, no waits
- [ ] Proper TypeScript typing for all methods

### Test Specifications
- [ ] All tests follow the spec checklist completely
- [ ] Each test has @testid and relevant tags (@smoke, @regression, etc.)
- [ ] AAA pattern is followed
- [ ] Every action/assertion is in test.step()
- [ ] No hardcoded data - uses config/utils
- [ ] Web-first assertions are used
- [ ] beforeEach handles clean state

### Configuration Classes
- [ ] All config follows structure guidelines
- [ ] Uses environment variables for sensitive data
- [ ] Provides default values
- [ ] Groups settings logically
- [ ] Includes helper methods
- [ ] TypeScript interfaces defined
- [ ] No hardcoded secrets

### Utility Classes
- [ ] All utilities follow the utils checklist completely
- [ ] Pure, side-effect free functions
- [ ] Full TypeScript typing + JSDoc
- [ ] Uses Faker for test data generation
- [ ] Grouped by domain/feature
- [ ] No UI-specific logic
- [ ] No hardcoded data
- [ ] Static class methods or exported functions

### Overall Framework
- [ ] Proper folder structure maintained (pages/, tests/, config/, utils/)
- [ ] All test scenarios from the provided file implemented and working
- [ ] TypeScript strict mode enabled
- [ ] Code is production-ready and maintainable
- [ ] NO documentation files created (unless requested)
- [ ] Fixtures implemented for dependency injection (if applicable)
- [ ] Models/interfaces defined for data structures (if applicable)
- [ ] All index.ts files properly export modules
- [ ] Framework is adaptable and not hardcoded to specific applications

### Pre-Generation Setup ⭐ CRITICAL
- [ ] **Feature branch created FIRST** before any other work
- [ ] Branch name follows pattern: `demo-DDMMYYYY` or `demo-DDMMYYYY-##`
- [ ] Currently on feature branch (not main/master)
- [ ] Branch creation verified with `git branch --show-current`
- [ ] **Exploratory Testing completed** using Playwright MCP server
- [ ] All test scenario steps executed manually via MCP browser tools
- [ ] All selectors documented and verified (data-test, role, label, text)
- [ ] Page structures and element hierarchies understood
- [ ] Application-specific patterns identified (e.g., <YOUR_APPLICATION> cart items selector)
- [ ] Edge cases and quirks documented
- [ ] Ready to proceed with code generation based on explored findings

### Test Execution & Verification ⭐ CRITICAL
- [ ] Tests executed successfully (headed or headless mode)
- [ ] All tests pass
- [ ] No flaky tests (verified with multiple runs)
- [ ] HTML report generated and reviewed
- [ ] Test execution time is reasonable
- [ ] No console errors during execution
- [ ] All test steps visible in report
- [ ] Screenshots/videos available for failures (if any)
- [ ] Final test summary provided with metrics
- [ ] Framework verified as production-ready

### Post-Execution Git Workflow ⭐ CRITICAL
- [ ] User asked about documentation updates (README and JSDoc)
- [ ] Documentation generated/updated if user requested
- [ ] README.md updated with framework information (if requested)
- [ ] JSDoc API documentation generated in `docs/` folder (if requested)
- [ ] JSDoc configuration file created (if applicable)
- [ ] npm scripts added for documentation generation (if applicable)
- [ ] .gitignore updated to exclude docs folder (if applicable)
- [ ] User asked about committing and pushing changes
- [ ] User decision recorded (commit & push / commit only / manual later)
- [ ] Changes committed to feature branch (if user agreed)
- [ ] Commit message includes documentation updates (if applicable)
- [ ] Changes pushed to remote repository (if user agreed)
- [ ] Pipeline integration instructions provided
- [ ] Merge request creation guidance given
- [ ] Final status confirmed with user

