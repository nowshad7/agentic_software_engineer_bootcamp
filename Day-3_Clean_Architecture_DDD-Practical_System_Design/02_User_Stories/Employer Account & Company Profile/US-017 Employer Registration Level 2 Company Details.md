# US-017 Employer Registration Level 2 Company Details

| Field | Value |
|---|---|
| ID | US-017 |
| Title | Employer Registration Level 2 Company Details |
| Actor | Employer |
| Bounded Context | Employer Account & Company Profile |
| Domain | Employer Management & Verification |
| Domain Type | Supporting |
| Priority | Must |
| SRS | FR-13 |

## Story

As an Employer, I want to add my company's website, industry, company size, address, description and supplementary document attachments (Level 2), so that job seekers and MoL get a full picture of my company.

## Acceptance Criteria

1. **Complete Level 2**
   - **Given** my employer account is active
   - **When** I enter website, industry, company size, address and company description and attach supplementary documents
   - **Then** Level 2 is saved and the details appear on my company profile
2. **Industry and size from lists**
   - **Given** I am on Level 2
   - **When** I choose industry and company size
   - **Then** I pick from defined values, not free text

## SRS Traceability

- **FR-13** (SHALL): “The system SHALL provide a stepwise registration process for employers: Level 1: Company name, email, mobile number, company ID, and registration number (if registered); Level 2: Website, industry, company size, address, company description, and attachments for supplementary documents”

## Notes

- Assumption: industry and company size are reference values managed by administrators (FR-44).
- Depends on: [US-016 Employer Account Activation by OTP](../Identity%20%26%20Access/US-016%20Employer%20Account%20Activation%20by%20OTP.md), [US-050 Manage Skills, Occupations and Training Taxonomies](../Skills%20%26%20Occupation%20Taxonomy/US-050%20Manage%20Skills%2C%20Occupations%20and%20Training%20Taxonomies.md).
- Needed by: [US-021 Company Profile Page](../Employer%20Account%20%26%20Company%20Profile/US-021%20Company%20Profile%20Page.md), [US-023 Manage Company Documents](../Employer%20Account%20%26%20Company%20Profile/US-023%20Manage%20Company%20Documents.md), [US-046 Approve Pending Employer Registrations](../Administration%20%26%20Moderation/US-046%20Approve%20Pending%20Employer%20Registrations.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
