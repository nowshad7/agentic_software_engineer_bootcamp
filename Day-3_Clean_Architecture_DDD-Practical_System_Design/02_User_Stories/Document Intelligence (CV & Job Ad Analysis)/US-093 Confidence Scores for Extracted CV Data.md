# US-093 Confidence Scores for Extracted CV Data

| Field | Value |
|---|---|
| ID | US-093 |
| Title | Confidence Scores for Extracted CV Data |
| Actor | Job Seeker |
| Bounded Context | Document Intelligence (CV & Job Ad Analysis) |
| Domain | AI Job Matching & Recommendation |
| Domain Type | Core |
| Priority | Must |
| SRS | FR-83 |

## Story

As a Job Seeker, I want a confidence score for each piece of extracted CV information, with uncertain items highlighted, so that I know which parts to check by hand.

## Acceptance Criteria

1. **Scores shown**
   - **Given** my CV has been parsed
   - **When** I review the extracted information
   - **Then** each extracted field shows its confidence score
2. **Low confidence highlighted**
   - **Given** a field's confidence is below the review level
   - **When** I review the extracted information
   - **Then** the field is highlighted as needing manual verification

## SRS Traceability

- **FR-83** (SHALL): “The system SHALL provide confidence scores for extracted information and highlight areas that may need manual verification.”

## Notes

- Open question: the confidence level below which a field is highlighted is not stated.
- Depends on: [US-006 Auto-Fill Profile from CV](../Document%20Intelligence%20%28CV%20%26%20Job%20Ad%20Analysis%29/US-006%20Auto-Fill%20Profile%20from%20CV.md).
- Needed by: [US-092 Standardise Skills from CVs](../Document%20Intelligence%20%28CV%20%26%20Job%20Ad%20Analysis%29/US-092%20Standardise%20Skills%20from%20CVs.md), [US-094 Review and Correct Parsed CV Data](../Document%20Intelligence%20%28CV%20%26%20Job%20Ad%20Analysis%29/US-094%20Review%20and%20Correct%20Parsed%20CV%20Data.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
