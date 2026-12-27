# US-091 Parse Arabic and English CVs

| Field | Value |
|---|---|
| ID | US-091 |
| Title | Parse Arabic and English CVs |
| Actor | Job Seeker |
| Bounded Context | Document Intelligence (CV & Job Ad Analysis) |
| Domain | AI Job Matching & Recommendation |
| Domain Type | Core |
| Priority | Must |
| SRS | FR-81 |

## Story

As a Job Seeker, I want my CV to be parsed whether it is in Arabic or English, so that I can use the CV I already have.

## Acceptance Criteria

1. **Arabic CV**
   - **Given** I upload a CV written in Arabic
   - **When** it is parsed
   - **Then** the information is extracted correctly
2. **English CV**
   - **Given** I upload a CV written in English
   - **When** it is parsed
   - **Then** the information is extracted correctly
3. **Mixed CV**
   - **Given** my CV mixes Arabic and English
   - **When** it is parsed
   - **Then** information in both languages is extracted

## SRS Traceability

- **FR-81** (SHALL): “The system SHALL support multiple languages in resume parsing, with primary focus on Arabic and English.”

## Notes

- Open question: other languages are allowed ("multiple languages") but only Arabic and English are the primary focus; expected quality for others is not stated.
- Depends on: [US-006 Auto-Fill Profile from CV](../Document%20Intelligence%20%28CV%20%26%20Job%20Ad%20Analysis%29/US-006%20Auto-Fill%20Profile%20from%20CV.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
