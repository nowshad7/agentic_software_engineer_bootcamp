# US-019 Manual Employer Verification by MoL

| Field | Value |
|---|---|
| ID | US-019 |
| Title | Manual Employer Verification by MoL |
| Actor | MoL / PEF Administrator |
| Bounded Context | Employer Verification |
| Domain | Employer Management & Verification |
| Domain Type | Supporting |
| Priority | Must |
| SRS | FR-16 |

## Story

As a MoL / PEF Administrator, I want to manually verify an employer whose automatic verification failed, using the submitted registration details and/or direct contact, so that genuine employers are not blocked by gaps in government data.

## Acceptance Criteria

1. **Queue of failed verifications**
   - **Given** automatic verification has failed for some employers
   - **When** I open the manual verification queue
   - **Then** each employer is listed with the registration details they submitted and the reason automatic verification failed
2. **Approve**
   - **Given** I have checked an employer's details or contacted them directly
   - **When** I mark the employer verified
   - **Then** the Verified Employer badge appears next to the company name
   - **And** the employer is notified
   - **And** my decision is written to the admin audit log
3. **Reject**
   - **Given** I could not confirm an employer's details
   - **When** I reject verification with a reason
   - **Then** the employer stays unverified
   - **And** the employer is notified with the reason

## SRS Traceability

- **FR-16** (SHALL): “If automatic verification fails, the Ministry of Labor (MoL) SHALL be able to manually verify the employer’s account based on submitted registration details and/or direct contact.”

## Notes

- The SRS names MoL as the verifier; PEF staff are assumed not to verify employers unless MoL decides otherwise.
- Depends on: [US-018 Automatic Employer Verification](../Employer%20Verification/US-018%20Automatic%20Employer%20Verification.md), [US-047 Audit Log of Administrative Actions](../Administration%20%26%20Moderation/US-047%20Audit%20Log%20of%20Administrative%20Actions.md), [US-146 Email Notifications for Important Events](../Notification/US-146%20Email%20Notifications%20for%20Important%20Events.md).
- Needed by: [US-020 Verified Employer Badge](../Employer%20Verification/US-020%20Verified%20Employer%20Badge.md), [US-023 Manage Company Documents](../Employer%20Account%20%26%20Company%20Profile/US-023%20Manage%20Company%20Documents.md), [US-046 Approve Pending Employer Registrations](../Administration%20%26%20Moderation/US-046%20Approve%20Pending%20Employer%20Registrations.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
