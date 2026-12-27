# US-046 Approve Pending Employer Registrations

| Field | Value |
|---|---|
| ID | US-046 |
| Title | Approve Pending Employer Registrations |
| Actor | MoL / PEF Administrator |
| Bounded Context | Administration & Moderation |
| Domain | Platform Administration |
| Domain Type | Supporting |
| Priority | Must |
| SRS | FR-40 |

## Story

As a MoL / PEF Administrator, I want to view pending employer registrations and approve them based on the submitted profile information, so that only genuine employers can post jobs.

## Acceptance Criteria

1. **Pending list**
   - **Given** employers have registered
   - **When** I open pending employer registrations
   - **Then** each one is listed with its submitted profile information
2. **Approve**
   - **Given** I have reviewed a pending registration
   - **When** I approve it
   - **Then** the employer account becomes approved
   - **And** the employer is notified
3. **Audit**
   - **Given** I have approved a registration
   - **When** I open the admin audit log
   - **Then** the approval is recorded

## SRS Traceability

- **FR-40** (SHALL): “The system SHALL provide tools for administrators to assist users with account recovery and technical issues, view pending employer registrations and approve them based on submitted profile information.”

## Notes

- Open question: whether registration approval (FR-40) and manual verification (FR-16) are one step or two.
- Depends on: [US-017 Employer Registration Level 2 Company Details](../Employer%20Account%20%26%20Company%20Profile/US-017%20Employer%20Registration%20Level%202%20Company%20Details.md), [US-047 Audit Log of Administrative Actions](../Administration%20%26%20Moderation/US-047%20Audit%20Log%20of%20Administrative%20Actions.md), [US-019 Manual Employer Verification by MoL](../Employer%20Verification/US-019%20Manual%20Employer%20Verification%20by%20MoL.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
