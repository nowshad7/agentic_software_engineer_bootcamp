# US-073 Semantic Job Search

| Field | Value |
|---|---|
| ID | US-073 |
| Title | Semantic Job Search |
| Actor | Job Seeker |
| Bounded Context | Job Search & Discovery |
| Domain | Job Posting & Discovery |
| Domain Type | Supporting |
| Priority | Must |
| SRS | FR-61 |

## Story

As a Job Seeker, I want the search to understand the intent behind my query, so that I find relevant jobs even when they use different words.

## Acceptance Criteria

1. **Intent, not words**
   - **Given** a job is titled "Software Developer"
   - **When** I search "programming job"
   - **Then** the job appears in the results
2. **Arabic and English**
   - **Given** jobs are written in Arabic and English
   - **When** I search in either language
   - **Then** relevant jobs in both languages are found

## SRS Traceability

- **FR-61** (SHALL): “The system SHALL provide semantic search capabilities that understand the intent behind search queries.”

## Notes

- Assumption: semantic search works across Arabic and English, following FR-81's language focus.
- Depends on: [US-071 Basic Keyword Job Search](../Job%20Search%20%26%20Discovery/US-071%20Basic%20Keyword%20Job%20Search.md), [US-086 Analyse Job Descriptions for Key Attributes](../Document%20Intelligence%20%28CV%20%26%20Job%20Ad%20Analysis%29/US-086%20Analyse%20Job%20Descriptions%20for%20Key%20Attributes.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
