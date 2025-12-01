# Placeholder Configuration Guide - User Story Generation

This document provides a complete reference for all placeholders that need to be replaced in the generic user story generation prompt.

## 🎯 Quick Start

Before using the prompt, use your editor's **Find and Replace** feature to replace all placeholders with your application-specific values.

## 📋 Complete Placeholder Reference

### Core Application Placeholders

| Placeholder | Type | Description | Example Values |
|------------|------|-------------|----------------|
| `{APPLICATION_NAME}` | **REQUIRED** | Your application/system name | `Salesforce`, `SAP ERP`, `Oracle EBS`, `Workday`, `Custom CRM` |
| `{PROJECT_CODE}` | **REQUIRED** | Project identifier for this FSD | `CRM-2025`, `ERP-1234`, `WEB-5678`, `P2P-20202` |
| `{YOUR_WORKSPACE_FOLDER}` | **REQUIRED** | Full path to save user stories | `C:\Projects\MyApp\`, `/home/user/projects/` |

### Module Definition Placeholders

| Placeholder | Type | Description | Example Values |
|------------|------|-------------|----------------|
| `{MODULE_1}` | **REQUIRED** | First module full name | `Sales Management`, `User Administration`, `Order Processing` |
| `{MODULE_2}` | **REQUIRED** | Second module full name | `Inventory Control`, `Payment Gateway`, `Customer Service` |
| `{MODULE_3}` | Optional | Third module full name | `Financial Reporting`, `Analytics Dashboard` |
| `{MODULE_4}` | Optional | Fourth module full name | `Human Resources`, `Project Management` |
| `{MODULE_5}` | Optional | Fifth module full name | `Warehouse Operations`, `Supply Chain` |

### Module Abbreviation Placeholders

| Placeholder | Type | Description | Example Values |
|------------|------|-------------|----------------|
| `{MOD1}` | **REQUIRED** | First module abbreviation (2-3 letters) | `SLS`, `USR`, `ORD` |
| `{MOD2}` | **REQUIRED** | Second module abbreviation (2-3 letters) | `INV`, `PAY`, `CST` |
| `{MOD3}` | Optional | Third module abbreviation | `FIN`, `ANL`, `RPT` |
| `{MOD4}` | Optional | Fourth module abbreviation | `HR`, `PM`, `PRJ` |
| `{MOD5}` | Optional | Fifth module abbreviation | `WH`, `WMS`, `SC` |

### Azure DevOps Tagging Placeholders

| Placeholder | Type | Description | Example Values |
|------------|------|-------------|----------------|
| `{application-tag}` | **REQUIRED** | Tag for your application (lowercase) | `salesforce`, `sap`, `custom-crm`, `myapp` |
| `{module}` | Context | Module tag (lowercase) | `sales`, `inventory`, `finance` |
| `{feature-area}` | Context | Feature area tag (lowercase) | `validation`, `workflow`, `integration` |

### User Story Context Placeholders

| Placeholder | Description | Example Values |
|------------|-------------|----------------|
| `{USER_ROLE}` | User role/persona | `Sales Manager`, `Administrator`, `Clerk`, `Analyst` |
| `{CAPABILITY_DESCRIPTION}` | User capability | `create sales orders with discounts`, `approve invoices` |
| `{BUSINESS_VALUE}` | Business value/outcome | `streamline the order process`, `reduce manual errors` |
| `{ENTITY}` | Business entity | `Customer`, `Order`, `Invoice`, `Product`, `Employee` |
| `{entity}` | Entity (lowercase) | `customer`, `order`, `invoice` |

### Technical Component Placeholders

| Placeholder | Description | Example Values |
|------------|-------------|----------------|
| `{entity_table}` | Database table/entity | `CustomerTable`, `OrderHeader`, `InvoiceLines` |
| `{screen_name}` | Screen/form name | `CustomerDetailsScreen`, `OrderEntryForm` |
| `{data_source}` | Data source/API | `CustomerService`, `OrderAPI`, `InventoryDatabase` |
| `{workflow_event}` | Workflow trigger | `submitToApproval`, `onStatusChange`, `afterSave` |
| `{component_class}` | Component/class name | `OrderValidator`, `NotificationHandler` |
| `{data_type}` | Field data type | `String`, `Integer`, `DateTime`, `Boolean` |
| `{AuditField1}`, `{AuditField2}` | Audit field names | `CreatedBy`, `ModifiedDateTime`, `ApprovedBy` |
| `{Privilege1}`, `{Privilege2}` | Security privileges | `OrderCreate`, `InvoiceApprove`, `CustomerView` |

### Performance & Configuration Placeholders

| Placeholder | Description | Example Values |
|------------|-------------|----------------|
| `{X}` | Numeric value (time, count, etc.) | `2`, `5`, `10`, `50`, `100` |
| `{number}` | Count of items | `2 fields`, `3 audit fields`, `5 test cases` |
| `{configuration}` | Configuration setting | `active budget config`, `default price list` |
| `{parameters}` | Query/API parameters | `cycle time span`, `customer filter`, `date range` |
| `{status}` | Record status | `Draft`, `Approved`, `Pending`, `Active` |

## 🔧 Step-by-Step Replacement Guide

### Step 1: Define Your Application

```
Find: {APPLICATION_NAME}
Replace: [Your App Name]

Example: Salesforce
Example: Custom ERP System
Example: SAP S/4HANA
```

### Step 2: Define Your Project Code

```
Find: {PROJECT_CODE}
Replace: [Your Project Identifier]

Example: CRM-2025
Example: ERP-FINANCE-001
Example: WEB-PORTAL-V2
```

### Step 3: Define Output Location

```
Find: {YOUR_WORKSPACE_FOLDER}
Replace: [Full Path to Your Workspace]

Example: C:\Projects\MyApp\
Example: /home/user/projects/myapp/
Example: D:\Development\CRM\
```

### Step 4: Define Your Modules

List your application's main modules:

```
Module 1: Sales Management (SLS)
Module 2: Inventory Control (INV)
Module 3: Financial Reporting (FIN)
Module 4: Human Resources (HR)
Module 5: Customer Service (CS)
```

### Step 5: Replace Module Placeholders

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

### Step 6: Replace Tags

```
Find: {application-tag}
Replace: myapp

Example: salesforce, sap, custom-erp
```

## 📝 Real-World Examples

### Example 1: Salesforce CRM Implementation

```
{APPLICATION_NAME} → Salesforce
{PROJECT_CODE} → SFDC-2025-Q1
{YOUR_WORKSPACE_FOLDER} → C:\Projects\Salesforce\
{MODULE_1} → Sales Cloud
{MOD1} → SLS
{MODULE_2} → Service Cloud
{MOD2} → SVC
{MODULE_3} → Marketing Cloud
{MOD3} → MKT
{application-tag} → salesforce
```

### Example 2: Custom ERP System

```
{APPLICATION_NAME} → CompanyERP
{PROJECT_CODE} → ERP-FIN-2025
{YOUR_WORKSPACE_FOLDER} → D:\ERP-Project\
{MODULE_1} → Order Management
{MOD1} → OM
{MODULE_2} → Warehouse Management
{MOD2} → WM
{MODULE_3} → Financial Accounting
{MOD3} → FA
{MODULE_4} → Human Resources
{MOD4} → HR
{application-tag} → company-erp
```

### Example 3: SAP S/4HANA Implementation

```
{APPLICATION_NAME} → SAP S/4HANA
{PROJECT_CODE} → SAP-MM-2025
{YOUR_WORKSPACE_FOLDER} → C:\SAP-Implementation\
{MODULE_1} → Materials Management
{MOD1} → MM
{MODULE_2} → Sales and Distribution
{MOD2} → SD
{MODULE_3} → Financial Accounting
{MOD3} → FI
{MODULE_4} → Controlling
{MOD4} → CO
{application-tag} → sap-s4hana
```

### Example 4: E-Commerce Web Application

```
{APPLICATION_NAME} → ShopifyPlus
{PROJECT_CODE} → ECOM-CART-2025
{YOUR_WORKSPACE_FOLDER} → /Users/dev/ecommerce/
{MODULE_1} → Shopping Cart
{MOD1} → CRT
{MODULE_2} → Payment Gateway
{MOD2} → PAY
{MODULE_3} → Inventory Sync
{MOD3} → INV
{MODULE_4} → Customer Portal
{MOD4} → CP
{application-tag} → shopify-plus
```

## ✅ Validation Checklist

After replacing placeholders, verify:

- [ ] All `{APPLICATION_NAME}` instances replaced
- [ ] `{PROJECT_CODE}` replaced with your project identifier
- [ ] `{YOUR_WORKSPACE_FOLDER}` replaced with full output path
- [ ] All `{MODULE_X}` instances replaced (at least MODULE_1 and MODULE_2)
- [ ] All `{MODX}` instances replaced (at least MOD1 and MOD2)
- [ ] `{application-tag}` replaced with lowercase application identifier
- [ ] No remaining `{PLACEHOLDER}` syntax in the document
- [ ] Module abbreviations are 2-3 letters, uppercase
- [ ] Application tag is lowercase with hyphens
- [ ] Output folder path exists or can be created

## 🔍 Find Remaining Placeholders

Use this regex pattern to find any remaining placeholders:

```regex
\{[A-Z_a-z0-9]+\}
```

Or search for: `{`

## 💡 Best Practices

1. **Use Short Abbreviations**: Keep module abbreviations to 2-3 letters (e.g., `SLS`, `INV`, `HR`)
2. **Be Consistent**: Use the same naming convention throughout
3. **Document Your Mappings**: Keep a reference document with your module mappings
4. **Use Lowercase Tags**: Tags should be lowercase with hyphens (e.g., `sales-order`, `inventory-mgmt`)
5. **Use Absolute Paths**: Use absolute paths for `{YOUR_WORKSPACE_FOLDER}` to avoid confusion
6. **Test Before Use**: Generate one sample user story to verify all placeholders are replaced

## 📞 Need Help?

If you encounter issues:
1. Check the **Placeholder Configuration Guide** section in `prompt.md`
2. Review the examples above
3. Verify all required placeholders are replaced
4. Check for typos in placeholder names
5. Ensure output folder path is valid

## 🎓 Technical Component Examples

### Data Model Placeholders

```
{entity_table} → CustomerMaster, OrderHeader, InvoiceDetail
{data_type} → VARCHAR(50), INTEGER, DATETIME, BOOLEAN
{AuditField1} → CreatedBy, CreatedDate, ModifiedBy, ModifiedDate
```

### UI Component Placeholders

```
{screen_name} → CustomerDetailsForm, OrderEntryScreen, InvoiceListView
{Section Name} → Personal Information, Address Details, Payment Methods
```

### Integration Placeholders

```
{data_source} → CustomerAPI, InventoryService, PaymentGateway
{workflow_event} → onSubmit, afterApproval, beforeSave
{component_class} → ValidationHandler, NotificationService
```

### Security Placeholders

```
{Privilege1} → CustomerCreate, OrderView, InvoiceApprove
{Role} → SalesManager, Administrator, Accountant
```

---

**Note**: D365 examples in the prompt are kept for reference. Use them as a guide for structuring your own application-specific user stories.
