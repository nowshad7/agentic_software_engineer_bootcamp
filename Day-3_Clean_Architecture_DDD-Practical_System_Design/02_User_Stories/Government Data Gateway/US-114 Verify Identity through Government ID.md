# US-114 Verify Identity through Government ID

| Field | Value |
|---|---|
| ID | US-114 |
| Title | Verify Identity through Government ID |
| Actor | Job Seeker |
| Bounded Context | Government Data Gateway |
| Domain | Government Data Integration |
| Domain Type | Supporting |
| Priority | Should |
| SRS | FR-107 |

## Story

As a Job Seeker, I want the option to verify my identity through the government ID system, so that employers and MoL can trust that I am who I say I am.

## Acceptance Criteria

1. **Verify**
   - **Given** I choose to verify my identity
   - **When** I give my government ID number and it matches my profile details
   - **Then** my identity is marked verified
2. **Mismatch**
   - **Given** I choose to verify my identity
   - **When** the government record does not match my profile
   - **Then** my identity is not marked verified
   - **And** I am told which details did not match
3. **Optional**
   - **Given** I do not verify my identity
   - **When** I use the platform
   - **Then** I can still use all job seeker features

## SRS Traceability

- **FR-107** (SHOULD): “The system SHOULD provide options for identity verification through government ID systems.”

## Notes

- Assumption: identity verification is optional for job seekers ("provide options").
- Depends on: [US-112 Connect to MoL, PEF and Government Databases](../Government%20Data%20Gateway/US-112%20Connect%20to%20MoL%2C%20PEF%20and%20Government%20Databases.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
