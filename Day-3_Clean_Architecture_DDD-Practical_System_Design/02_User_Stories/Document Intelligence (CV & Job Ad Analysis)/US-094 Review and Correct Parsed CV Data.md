# US-094 Review and Correct Parsed CV Data

| Field | Value |
|---|---|
| ID | US-094 |
| Title | Review and Correct Parsed CV Data |
| Actor | Job Seeker |
| Bounded Context | Document Intelligence (CV & Job Ad Analysis) |
| Domain | AI Job Matching & Recommendation |
| Domain Type | Core |
| Priority | Must |
| SRS | FR-84 |

## Story

As a Job Seeker, I want to review and correct the information parsed from my CV, so that my profile is accurate even when the parser makes mistakes.

## Acceptance Criteria

1. **Correct a field**
   - **Given** my CV has been parsed
   - **When** I change a wrong value and confirm
   - **Then** my profile keeps my corrected value
2. **Accept**
   - **Given** the parsed values are right
   - **When** I confirm them
   - **Then** they are saved to my profile
3. **Re-upload does not overwrite silently**
   - **Given** I corrected parsed data
   - **When** I upload a new CV
   - **Then** I am asked before my corrected values are replaced

## SRS Traceability

- **FR-84** (SHALL): “The system SHALL allow job seekers to review and correct parsed information.”

## Notes

- Assumption: corrections are not overwritten without asking.
- Depends on: [US-006 Auto-Fill Profile from CV](../Document%20Intelligence%20%28CV%20%26%20Job%20Ad%20Analysis%29/US-006%20Auto-Fill%20Profile%20from%20CV.md), [US-093 Confidence Scores for Extracted CV Data](../Document%20Intelligence%20%28CV%20%26%20Job%20Ad%20Analysis%29/US-093%20Confidence%20Scores%20for%20Extracted%20CV%20Data.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
