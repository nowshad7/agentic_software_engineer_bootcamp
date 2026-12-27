# US-020 Verified Employer Badge

| Field | Value |
|---|---|
| ID | US-020 |
| Title | Verified Employer Badge |
| Actor | Job Seeker |
| Bounded Context | Employer Verification |
| Domain | Employer Management & Verification |
| Domain Type | Supporting |
| Priority | Must |
| SRS | FR-17 |

## Story

As a Job Seeker, I want to see a Verified Employer badge next to the names of verified companies, so that I can trust the employers I apply to.

## Acceptance Criteria

1. **Verified company**
   - **Given** a company has been verified automatically or by MoL
   - **When** I see its name on a job posting, search result or company profile
   - **Then** a Verified Employer badge is shown next to the name
2. **Unverified company**
   - **Given** a company is not verified
   - **When** I see its name anywhere on the platform
   - **Then** no badge is shown

## SRS Traceability

- **FR-17** (SHALL): “The system SHALL display a Verified Employer badge next to the names of verified companies to enhance trust for job seekers and provide added value to employers who complete the verification process.”

## Notes

- Open question: whether verification can be revoked and the badge removed is not stated.
- Depends on: [US-018 Automatic Employer Verification](../Employer%20Verification/US-018%20Automatic%20Employer%20Verification.md), [US-019 Manual Employer Verification by MoL](../Employer%20Verification/US-019%20Manual%20Employer%20Verification%20by%20MoL.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
