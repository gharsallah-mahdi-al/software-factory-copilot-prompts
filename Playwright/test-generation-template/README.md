# Playwright Test Generation Template

## 📋 Overview

Simple template for generating Playwright tests from user scenarios without full framework setup.

## ✅ Prerequisites

- Existing Playwright project
- Application under test accessible
- Test scenario defined

## 📝 Customization Guide

### Required Information

- **Application Name**: `<YOUR_APPLICATION>`
- **Test Scenario Description**: Clear test objective
- **Feature Under Test**: Component or feature name
- **Expected Outcome**: What should happen
- **Environment**: dev/staging/uat

### Test Steps Format

1. Step 1 (e.g., Navigate to login page)
2. Step 2 (e.g., Enter username)
3. Step 3 (e.g., Enter password)
4. Step 4 (e.g., Click login button)

## 🚀 Usage

```
Create a Playwright test for <YOUR_APPLICATION> that verifies:
1. Login to application
2. Navigate to <FEATURE>
3. Fill in required fields
4. Submit form
5. Verify success message
```

## 📤 Output Format

```typescript
import { test, expect } from "@playwright/test";

test.describe("<Feature>", () => {
  test("<Test name>", async ({ page }) => {
    // Test implementation
  });
});
```

## 💡 Tips

**Tip 1**: Use Page Object Model for maintainability
**Tip 2**: Add meaningful assertions
**Tip 3**: Use test data generators
**Tip 4**: Handle authentication properly

---

**Version**: 1.0  
**Last Updated**: November 2025
