# US-086 Analyse Job Descriptions for Key Attributes

| Field | Value |
|---|---|
| ID | US-086 |
| Title | Analyse Job Descriptions for Key Attributes |
| Actor | System |
| Bounded Context | Document Intelligence (CV & Job Ad Analysis) |
| Domain | AI Job Matching & Recommendation |
| Domain Type | Core |
| Priority | Must |
| SRS | FR-73, FR-74 |

## Story

As the System, I want to use NLP keyword and semantic analysis on each posted job description to identify key attributes such as required skills, experience levels and job categories, so that matching understands what a job needs beyond the exact words used.

## Acceptance Criteria

1. **Attributes extracted**
   - **Given** an employer posts a job description
   - **When** it is analysed
   - **Then** the required skills, experience level and job category are identified
2. **Beyond keywords**
   - **Given** a job description says "must be able to build web applications" without naming a skill
   - **When** it is analysed
   - **Then** a related standard skill such as web development is identified
3. **Standard terms**
   - **Given** attributes are identified
   - **When** they are stored
   - **Then** they are coded against the skills and occupation taxonomy

## SRS Traceability

- **FR-73** (SHALL): “The system SHALL use natural language processing (NLP) to understand the semantic meaning of job descriptions and resumes beyond keyword matching.”
- **FR-74** (SHALL): “The system SHALL perform keyword and semantic analysis on posted job descriptions to identify key attributes such as required skills, experience levels, and job categories.”

## Notes

- Depends on: [US-050 Manage Skills, Occupations and Training Taxonomies](../Skills%20%26%20Occupation%20Taxonomy/US-050%20Manage%20Skills%2C%20Occupations%20and%20Training%20Taxonomies.md).
- Needed by: [US-062 Create Job Posting with Title, Summary and Skills](../Job%20Posting/US-062%20Create%20Job%20Posting%20with%20Title%2C%20Summary%20and%20Skills.md), [US-073 Semantic Job Search](../Job%20Search%20%26%20Discovery/US-073%20Semantic%20Job%20Search.md), [US-084 Calculate Match Score](../Matching/US-084%20Calculate%20Match%20Score.md), [US-127 Skill Demand Trends and Skill Gaps](../Labour%20Market%20Analytics/US-127%20Skill%20Demand%20Trends%20and%20Skill%20Gaps.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
