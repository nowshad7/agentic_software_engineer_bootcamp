# US-092 Standardise Skills from CVs

| Field | Value |
|---|---|
| ID | US-092 |
| Title | Standardise Skills from CVs |
| Actor | System |
| Bounded Context | Document Intelligence (CV & Job Ad Analysis) |
| Domain | AI Job Matching & Recommendation |
| Domain Type | Core |
| Priority | Must |
| SRS | FR-73, FR-82 |

## Story

As the System, I want to understand the meaning of skills written in resumes and map them to the standard skills list, so that matching compares like with like.

## Acceptance Criteria

1. **Synonym mapped**
   - **Given** a CV lists "MS Excel"
   - **When** skills are standardised
   - **Then** it is stored as the standard skill for Microsoft Excel
2. **Unknown skill**
   - **Given** a CV lists a skill with no standard match
   - **When** skills are standardised
   - **Then** it is kept as written and flagged for manual verification

## SRS Traceability

- **FR-73** (SHALL): “The system SHALL use natural language processing (NLP) to understand the semantic meaning of job descriptions and resumes beyond keyword matching.”
- **FR-82** (SHALL): “The system SHALL identify and standardize skills mentioned in resumes to facilitate matching.”

## Notes

- Assumption: unmatched skills are kept and flagged rather than dropped.
- Depends on: [US-006 Auto-Fill Profile from CV](../Document%20Intelligence%20%28CV%20%26%20Job%20Ad%20Analysis%29/US-006%20Auto-Fill%20Profile%20from%20CV.md), [US-050 Manage Skills, Occupations and Training Taxonomies](../Skills%20%26%20Occupation%20Taxonomy/US-050%20Manage%20Skills%2C%20Occupations%20and%20Training%20Taxonomies.md), [US-093 Confidence Scores for Extracted CV Data](../Document%20Intelligence%20%28CV%20%26%20Job%20Ad%20Analysis%29/US-093%20Confidence%20Scores%20for%20Extracted%20CV%20Data.md).
- Needed by: [US-084 Calculate Match Score](../Matching/US-084%20Calculate%20Match%20Score.md), [US-127 Skill Demand Trends and Skill Gaps](../Labour%20Market%20Analytics/US-127%20Skill%20Demand%20Trends%20and%20Skill%20Gaps.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
