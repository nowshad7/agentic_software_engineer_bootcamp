# US-116 Privacy-Compliant Use of Government Data

| Field | Value |
|---|---|
| ID | US-116 |
| Title | Privacy-Compliant Use of Government Data |
| Actor | Job Seeker |
| Bounded Context | Government Data Gateway |
| Domain | Government Data Integration |
| Domain Type | Supporting |
| Priority | Should |
| SRS | FR-109 |

## Story

As a Job Seeker, I want government data about me to be accessed and used only as data privacy regulations allow, so that my personal data is protected.

## Acceptance Criteria

1. **Need-to-use**
   - **Given** government data about me has been received
   - **When** a platform user opens my record
   - **Then** only the data their role is allowed to see is shown
2. **Purpose limit**
   - **Given** government data was obtained for verification
   - **When** the platform uses it
   - **Then** it is used only for verification and enrichment

## SRS Traceability

- **FR-109** (SHOULD): “The system SHOULD respect data privacy regulations when accessing and using government data.”

## Notes

- Open question: which privacy regulations apply (Palestinian law, GDPR as named in section 4.1) must be confirmed.
- Depends on: [US-059 Role-Based Access Control](../Identity%20%26%20Access/US-059%20Role-Based%20Access%20Control.md).
- Needed by: [US-112 Connect to MoL, PEF and Government Databases](../Government%20Data%20Gateway/US-112%20Connect%20to%20MoL%2C%20PEF%20and%20Government%20Databases.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
