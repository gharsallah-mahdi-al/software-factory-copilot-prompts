---
description: Generate individual Playwright tests from scenarios
version: "1.0.0"
author: Software Factory Team
input:
  - test_scenario
  - feature_name
---

﻿# Playwright Test Generation Template

Use this template to generate Playwright tests from user scenarios for your application.

## Required Information

- **Application Name**:
- **Test Scenario Description**:
- **Feature or Component Under Test**:
- **Expected Outcome**:
- **Environment (dev/staging/uat)**:

## Test Steps

Provide a detailed sequence of steps that the test should perform:

1. Step 1 (e.g., Navigate to login page)
2. Step 2 (e.g., Enter username)
3. Step 3 (e.g., Enter password)
4. Step 4 (e.g., Click login button)
5. ...

## Example Request

```
Create a Playwright test for our SalesForce application that verifies the creation of a new patient record. The test should:
1. Log in to the SalesForce application with existing credentials
2. Navigate to the Patient creation form
3. Fill in all required fields including name, address, date of birth, and contact information
4. Submit the form
5. Verify that the patient record was created successfully with a confirmation message
6. Verify that the patient appears in the patients list

The test should run in the staging environment and use the page object model pattern.
```

## Example Test File Structure

```typescript
import { test, expect } from "@playwright/test";
import { LoginPage } from "../pages/LoginPage";
import { PatientPage } from "../pages/PatientPage";
import { config } from "../config/staging";

test.describe("Patient Management", () => {
  test("Create new patient record", async ({ page }) => {
    // Test implementation here
  });
});
```

## Guidelines for Test Implementation

1. **Use Page Object Model**: Keep selectors in page classes for maintainability
2. **Handle Authentication Properly**: Use proper authentication methods
3. **Add Assertions**: Include meaningful assertions to verify expected behavior
4. **Use Test Data**: Randomize test data where possible to avoid conflicts
5. **Add Comments**: Document complex parts of the test
6. **Handle Timeouts**: Use appropriate waiting strategies
7. **Clean Up**: Include test cleanup if necessary

## Example Implementation for Playwright MCP

```javascript
const scenario = {
  name: "Create new patient",
  description: "Test that verifies patient creation functionality",
  steps: [
    "Navigate to the login page",
    "Enter valid credentials",
    "Click the login button",
    "Navigate to the Patients section",
    "Click on 'New Patient' button",
    "Fill in patient information",
    "Submit the form",
    "Verify success message is displayed",
    "Verify patient appears in the list",
  ],
};

// This can be used with the playwright_browser_generate_playwright_test tool
```

