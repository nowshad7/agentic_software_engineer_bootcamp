# US-113 Verify Educational Credentials

| Field | Value |
|---|---|
| ID | US-113 |
| Title | Verify Educational Credentials |
| Actor | Job Seeker |
| Bounded Context | Government Data Gateway |
| Domain | Government Data Integration |
| Domain Type | Supporting |
| Priority | Should |
| SRS | FR-106 |

## Story

As a Job Seeker, I want my educational credentials verified with the educational institution's database, so that employers can trust my qualifications.

## Acceptance Criteria

1. **Verified**
   - **Given** I listed a degree from an institution that is integrated
   - **When** verification runs and the institution confirms it
   - **Then** the degree is marked verified on my profile
2. **Not confirmed**
   - **Given** verification runs
   - **When** the institution does not confirm the degree
   - **Then** the degree is not marked verified
   - **And** I am told it could not be verified
3. **Institution not integrated**
   - **Given** my institution has no integration
   - **When** I view the degree
   - **Then** verification is shown as not available

## SRS Traceability

- **FR-106** (SHOULD): “The system SHOULD support verification of educational credentials through integration with educational institution databases.”

## Notes

- Depends on: [US-112 Connect to MoL, PEF and Government Databases](../Government%20Data%20Gateway/US-112%20Connect%20to%20MoL%2C%20PEF%20and%20Government%20Databases.md), [US-003 Job Seeker Onboarding Level 2 Professional Details](../Job%20Seeker%20Profile/US-003%20Job%20Seeker%20Onboarding%20Level%202%20Professional%20Details.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
