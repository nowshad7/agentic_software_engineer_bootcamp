# US-018 Automatic Employer Verification

| Field | Value |
|---|---|
| ID | US-018 |
| Title | Automatic Employer Verification |
| Actor | Employer |
| Bounded Context | Employer Verification |
| Domain | Employer Management & Verification |
| Domain Type | Supporting |
| Priority | Must |
| SRS | FR-15 |

## Story

As an Employer, I want my company to be verified automatically against government records using its registration number, VAT number and registered mobile number, so that I earn the Verified Employer badge without waiting for manual checks.

## Acceptance Criteria

1. **All details match**
   - **Given** I have submitted my registration number, VAT number and registered mobile number
   - **When** the platform checks them against the government databases and all three match
   - **Then** my company is marked verified
   - **And** the Verified Employer badge is shown next to my company name
2. **A detail does not match**
   - **Given** I have submitted my verification details
   - **When** any of them does not match the government record
   - **Then** automatic verification fails
   - **And** my request goes to MoL for manual verification
   - **And** I am told verification is pending manual review
3. **Government system unavailable**
   - **Given** I have submitted my verification details
   - **When** the government database cannot be reached
   - **Then** the request is treated as failed automatic verification and goes to MoL for manual verification

## SRS Traceability

- **FR-15** (SHALL): “The system SHALL provide an employer verification process that includes automatic verification using official information such as the employer’s registration number, VAT number, and registered mobile number as recorded in government databases.”

## Notes

- Open question: FR-13 does not list a VAT number field; confirm where the VAT number is collected.
- Assumption: an unreachable government system falls back to manual verification.
- Depends on: [US-015 Employer Registration Level 1 Company Identity](../Employer%20Account%20%26%20Company%20Profile/US-015%20Employer%20Registration%20Level%201%20Company%20Identity.md), [US-112 Connect to MoL, PEF and Government Databases](../Government%20Data%20Gateway/US-112%20Connect%20to%20MoL%2C%20PEF%20and%20Government%20Databases.md).
- Needed by: [US-019 Manual Employer Verification by MoL](../Employer%20Verification/US-019%20Manual%20Employer%20Verification%20by%20MoL.md), [US-020 Verified Employer Badge](../Employer%20Verification/US-020%20Verified%20Employer%20Badge.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
