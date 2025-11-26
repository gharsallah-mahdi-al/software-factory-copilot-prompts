# Placeholder Configuration Guide

This document provides a complete reference for all placeholders that need to be replaced in the generic test case generation prompt.

## 🎯 Quick Start

Before using the prompt, use your editor's **Find and Replace** feature to replace all placeholders with your application-specific values.

## 📋 Complete Placeholder Reference

### Core Application Placeholders

| Placeholder                       | Type         | Description                     | Example Values                                                          |
| --------------------------------- | ------------ | ------------------------------- | ----------------------------------------------------------------------- |
| `{APPLICATION_NAME}`              | **REQUIRED** | Your application/system name    | `Salesforce`, `SAP ERP`, `Oracle EBS`, `Workday`, `Custom CRM`, `MyApp` |
| `{LIST_YOUR_APPLICATION_MODULES}` | **REQUIRED** | Comma-separated list of modules | `Sales, Inventory, Finance, HR, Reporting`                              |

### Module Definition Placeholders

| Placeholder  | Type         | Description             | Example Values                                                |
| ------------ | ------------ | ----------------------- | ------------------------------------------------------------- |
| `{MODULE_1}` | **REQUIRED** | First module full name  | `Sales Management`, `User Management`, `Order Processing`     |
| `{MODULE_2}` | **REQUIRED** | Second module full name | `Inventory Control`, `Payment Processing`, `Customer Service` |
| `{MODULE_3}` | Optional     | Third module full name  | `Financial Reporting`, `Analytics`, `Configuration`           |
| `{MODULE_4}` | Optional     | Fourth module full name | `Human Resources`, `Project Management`                       |
| `{MODULE_5}` | Optional     | Fifth module full name  | `Warehouse Management`, `Supply Chain`                        |

### Module Abbreviation Placeholders

| Placeholder | Type         | Description                              | Example Values      |
| ----------- | ------------ | ---------------------------------------- | ------------------- |
| `{MOD1}`    | **REQUIRED** | First module abbreviation (2-3 letters)  | `SLS`, `USR`, `ORD` |
| `{MOD2}`    | **REQUIRED** | Second module abbreviation (2-3 letters) | `INV`, `PAY`, `CST` |
| `{MOD3}`    | Optional     | Third module abbreviation (2-3 letters)  | `FIN`, `ANL`, `CFG` |
| `{MOD4}`    | Optional     | Fourth module abbreviation (2-3 letters) | `HR`, `PM`          |
| `{MOD5}`    | Optional     | Fifth module abbreviation (2-3 letters)  | `WH`, `SC`          |

### Azure DevOps Placeholders

| Placeholder               | Type             | Description                    | Example Values                                       |
| ------------------------- | ---------------- | ------------------------------ | ---------------------------------------------------- |
| `{YOUR_ADO_ORGANIZATION}` | Required for ADO | Azure DevOps organization name | `contoso`, `mycompany`, `acme-corp`                  |
| `{YOUR_PROJECT_NAME}`     | Required for ADO | Azure DevOps project name      | `MyApp-Implementation`, `CRM-Project`, `ERP-Upgrade` |

### Tagging Placeholders

| Placeholder         | Type         | Description              | Example Values                                       |
| ------------------- | ------------ | ------------------------ | ---------------------------------------------------- |
| `{application_tag}` | **REQUIRED** | Tag for your application | `salesforce`, `sap`, `custom-crm`, `myapp`           |
| `{module_tag}`      | **REQUIRED** | Tag for module           | `sales`, `inventory`, `finance`, `hr`                |
| `{feature_tag}`     | **REQUIRED** | Tag for feature type     | `validation`, `workflow`, `integration`, `reporting` |

### Context Placeholders (Used in Examples)

| Placeholder                | Description            | Example Values                                           |
| -------------------------- | ---------------------- | -------------------------------------------------------- |
| `{USER_ROLE}`              | User role/persona      | `Sales Manager`, `Administrator`, `Clerk`, `Analyst`     |
| `{CAPABILITY_DESCRIPTION}` | User capability        | `create sales orders with discounts`, `approve invoices` |
| `{BUSINESS_VALUE}`         | Business value/outcome | `streamline the order process`, `improve visibility`     |
| `{ENTITY}`                 | Business entity name   | `Customer`, `Order`, `Invoice`, `Product`, `Employee`    |
| `{entity}`                 | Entity (lowercase)     | `customer`, `order`, `invoice`, `product`                |
| `{Field Name}`             | Field/attribute name   | `Status`, `Amount`, `Date`, `Description`                |
| `{data type}`              | Field data type        | `text`, `number`, `date`, `boolean`, `dropdown`          |
| `{default value}`          | Default field value    | `empty`, `0`, `current date`, `false`                    |

## 🔧 Step-by-Step Replacement Guide

### Step 1: Define Your Application

```
Find: {APPLICATION_NAME}
Replace: [Your App Name]

Example: Salesforce
```

### Step 2: Define Your Modules

List your application's main modules:

```
Module 1: Sales Management (SLS)
Module 2: Inventory Control (INV)
Module 3: Financial Reporting (FIN)
Module 4: Human Resources (HR)
Module 5: Configuration (CFG)
```

### Step 3: Replace Module Placeholders

```
Find: {MODULE_1}
Replace: Sales Management

Find: {MOD1}
Replace: SLS

Find: {MODULE_2}
Replace: Inventory Control

Find: {MOD2}
Replace: INV

[Repeat for all modules]
```

### Step 4: Replace Module List

```
Find: {LIST_YOUR_APPLICATION_MODULES}
Replace: Sales Management, Inventory Control, Financial Reporting, Human Resources, Configuration
```

### Step 5: Replace Azure DevOps Config (if applicable)

```
Find: {YOUR_ADO_ORGANIZATION}
Replace: mycompany

Find: {YOUR_PROJECT_NAME}
Replace: MyApp-Implementation
```

### Step 6: Replace Tags

```
Find: {application_tag}
Replace: myapp

Find: {module_tag}
Replace: sales

Find: {feature_tag}
Replace: validation
```

## 📝 Real-World Examples

### Example 1: Salesforce Implementation

```
{APPLICATION_NAME} → Salesforce
{MODULE_1} → Sales Cloud
{MOD1} → SLS
{MODULE_2} → Service Cloud
{MOD2} → SVC
{MODULE_3} → Marketing Cloud
{MOD3} → MKT
{LIST_YOUR_APPLICATION_MODULES} → Sales Cloud, Service Cloud, Marketing Cloud, Analytics, Configuration
{application_tag} → salesforce
```

### Example 2: Custom ERP System

```
{APPLICATION_NAME} → CompanyERP
{MODULE_1} → Order Management
{MOD1} → OM
{MODULE_2} → Warehouse Management
{MOD2} → WM
{MODULE_3} → Financial Accounting
{MOD3} → FA
{MODULE_4} → Human Resources
{MOD4} → HR
{LIST_YOUR_APPLICATION_MODULES} → Order Management, Warehouse Management, Financial Accounting, Human Resources, Procurement
{application_tag} → company-erp
```

### Example 3: SAP Implementation

```
{APPLICATION_NAME} → SAP S/4HANA
{MODULE_1} → Financial Accounting
{MOD1} → FI
{MODULE_2} → Controlling
{MOD2} → CO
{MODULE_3} → Materials Management
{MOD3} → MM
{MODULE_4} → Sales and Distribution
{MOD4} → SD
{LIST_YOUR_APPLICATION_MODULES} → Financial Accounting, Controlling, Materials Management, Sales and Distribution, Production Planning
{application_tag} → sap-s4hana
```

## ✅ Validation Checklist

After replacing placeholders, verify:

- [ ] All `{APPLICATION_NAME}` instances replaced
- [ ] All `{MODULE_X}` instances replaced
- [ ] All `{MODX}` instances replaced
- [ ] `{LIST_YOUR_APPLICATION_MODULES}` replaced with comma-separated list
- [ ] Azure DevOps placeholders replaced (if using ADO integration)
- [ ] Tag placeholders replaced
- [ ] No remaining `{PLACEHOLDER}` syntax in the document
- [ ] Module abbreviations are 2-3 letters, uppercase
- [ ] Module names are consistent throughout

## 🔍 Find Remaining Placeholders

Use this regex pattern to find any remaining placeholders:

```regex
\{[A-Z_]+\}
```

Or search for: `{`

## 💡 Best Practices

1. **Use Short Abbreviations**: Keep module abbreviations to 2-3 letters (e.g., `SLS`, `INV`, `HR`)
2. **Be Consistent**: Use the same naming convention throughout
3. **Document Your Mappings**: Keep a reference document with your module mappings
4. **Use Lowercase Tags**: Tags should be lowercase with hyphens (e.g., `sales-order`, `inventory-mgmt`)
5. **Test Before Use**: Generate a sample test case to verify all placeholders are replaced correctly

## 📞 Need Help?

If you encounter issues:

1. Check the **Placeholder Configuration Guide** section in `prompt.md`
2. Review the examples above
3. Verify all required placeholders are replaced
4. Check for typos in placeholder names

---

**Note**: D365 examples in the prompt are kept for reference. You can use them as a guide for structuring your own application-specific test cases.
