# Generic Application User Story Generation Template

## 📋 Overview

Generate Azure DevOps-compatible user stories from Functional Specification Documents (FSDs) with complete acceptance criteria. This is a **generic, customizable template** that works with any application (ERP, CRM, web apps, custom systems, etc.).

## ⚙️ Before You Start - Customize Placeholders

**IMPORTANT**: This prompt uses placeholders that you must replace with your application-specific values.

Replace these placeholders throughout the prompt:
- `{APPLICATION_NAME}` → Your application name
- `{MODULE_1}`, `{MODULE_2}` → Your application modules
- `{MOD1}`, `{MOD2}` → Module abbreviations (2-3 letters)
- `{PROJECT_CODE}` → Your project identifier
- `{YOUR_WORKSPACE_FOLDER}` → Path to save user stories

See the **Placeholder Configuration Guide** section in `prompt.md` for the complete list.

## ✅ Prerequisites

- FSD document (HTML or text format)
- FSD review report (optional but recommended)
- Azure DevOps project access
- Customized prompt with placeholders replaced

## 📝 Customization Guide

### Step 1: Customize Placeholders

Open `prompt.md` and replace all placeholders with your application-specific values:
- Application name
- Module names and abbreviations
- Project code
- Output folder path

### Step 2: Prepare FSD Document

- Export from Google Docs as HTML (File → Download → Web Page)
- Or convert Word/PDF to text
- Include screenshots/diagrams if available

### Step 3: Define Output Location

User stories saved to: `{YOUR_WORKSPACE_FOLDER}/user-stories/<PROJECT_CODE>/`

### Step 4: Review Generated Stories

- User story structure (As a... I want... So that...)
- Acceptance criteria (Given-When-Then format)
- Technical notes (implementation details)
- Traceability to FSD requirements

## 🚀 Usage

```
Generate Azure DevOps user stories from FSD document at:
sfds/<YOUR_PROJECT>.html

Include:
- User story statements
- Acceptance criteria in Given-When-Then format
- Technical notes for {APPLICATION_NAME} implementation
- Priority and story points
```

## 📤 Output Format

```
{YOUR_WORKSPACE_FOLDER}/user-stories/<PROJECT_CODE>/
├── US_INDEX.md
├── US_HIERARCHY.md
├── US_TRACEABILITY_MATRIX.md
└── user-stories/
    ├── US-001-<description>.md
    └── US-002-<description>.md
```

## 🎯 Supported Applications

This template works with **any application type**:
- ✅ ERP systems (SAP, Oracle, D365, NetSuite, etc.)
- ✅ CRM systems (Salesforce, Dynamics CRM, etc.)
- ✅ Custom enterprise applications
- ✅ Web applications
- ✅ Mobile applications
- ✅ Legacy systems

## 💡 Tips

**Tip 1**: Replace all placeholders before first use
**Tip 2**: Include FSD review report for better requirement extraction
**Tip 3**: Review acceptance criteria for completeness
**Tip 4**: Validate technical notes with developers
**Tip 5**: Keep D365 examples as reference but adapt to your context

## 📚 Reference

D365 examples are kept throughout the prompt for reference and clarity. Adapt them to your application's terminology and workflows.

---

**Version**: 2.0 (Generic Version)  
**Last Updated**: November 2025  
**Original**: D365-specific template  
**Current**: Generic application template
