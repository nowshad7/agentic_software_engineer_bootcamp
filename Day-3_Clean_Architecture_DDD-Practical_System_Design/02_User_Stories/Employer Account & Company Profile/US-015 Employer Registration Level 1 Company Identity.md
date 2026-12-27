# US-015 Employer Registration Level 1 Company Identity

| Field | Value |
|---|---|
| ID | US-015 |
| Title | Employer Registration Level 1 Company Identity |
| Actor | Employer |
| Bounded Context | Employer Account & Company Profile |
| Domain | Employer Management & Verification |
| Domain Type | Supporting |
| Priority | Must |
| SRS | FR-13 |

## Story

As an Employer, I want to register my company with its name, email, mobile number, company ID and registration number if registered (Level 1), so that my company gets an account on the platform.

## Acceptance Criteria

1. **Register with Level 1 data**
   - **Given** my company has no account
   - **When** I submit company name, email, mobile number, company ID and registration number
   - **Then** an employer account is created in a not-yet-activated state
   - **And** a one-time password is sent to the mobile number
2. **Unregistered company**
   - **Given** my company has no official registration number
   - **When** I submit Level 1 without a registration number
   - **Then** the account is created
3. **Required fields**
   - **Given** I am on Level 1
   - **When** I leave company name, email, mobile number or company ID empty
   - **Then** registration is refused and each missing field is named

## SRS Traceability

- **FR-13** (SHALL): “The system SHALL provide a stepwise registration process for employers: Level 1: Company name, email, mobile number, company ID, and registration number (if registered); Level 2: Website, industry, company size, address, company description, and attachments for supplementary documents”

## Notes

- Open question: what "company ID" means when distinct from the registration number.
- Needed by: [US-016 Employer Account Activation by OTP](../Identity%20%26%20Access/US-016%20Employer%20Account%20Activation%20by%20OTP.md), [US-018 Automatic Employer Verification](../Employer%20Verification/US-018%20Automatic%20Employer%20Verification.md), [US-042 Add and Manage Job Seekers, Employers and Job Offerings](../Administration%20%26%20Moderation/US-042%20Add%20and%20Manage%20Job%20Seekers%2C%20Employers%20and%20Job%20Offerings.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
