# US-127 Skill Demand Trends and Skill Gaps

| Field | Value |
|---|---|
| ID | US-127 |
| Title | Skill Demand Trends and Skill Gaps |
| Actor | Government Official |
| Bounded Context | Labour Market Analytics |
| Domain | Labour Market Intelligence |
| Domain Type | Supporting |
| Priority | Should |
| SRS | FR-123 |

## Story

As a Government Official, I want skill demand trends that show emerging requirements and skill gaps, so that training programmes can target the skills the market needs.

## Acceptance Criteria

1. **Emerging skills**
   - **Given** job postings require skills over time
   - **When** I open skill demand trends
   - **Then** I see the skills whose demand is growing fastest
2. **Skill gaps**
   - **Given** jobs require skills that few job seekers have
   - **When** I open skill gaps
   - **Then** those skills are listed with demand compared to supply

## SRS Traceability

- **FR-123** (SHOULD): “The system SHOULD analyze skill demand trends to identify emerging requirements and skill gaps.”

## Notes

- Depends on: [US-086 Analyse Job Descriptions for Key Attributes](../Document%20Intelligence%20%28CV%20%26%20Job%20Ad%20Analysis%29/US-086%20Analyse%20Job%20Descriptions%20for%20Key%20Attributes.md), [US-092 Standardise Skills from CVs](../Document%20Intelligence%20%28CV%20%26%20Job%20Ad%20Analysis%29/US-092%20Standardise%20Skills%20from%20CVs.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
