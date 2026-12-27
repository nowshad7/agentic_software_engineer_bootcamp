# US-072 Advanced Job Search by Employer-Defined Attributes

| Field | Value |
|---|---|
| ID | US-072 |
| Title | Advanced Job Search by Employer-Defined Attributes |
| Actor | Job Seeker |
| Bounded Context | Job Search & Discovery |
| Domain | Job Posting & Discovery |
| Domain Type | Supporting |
| Priority | Must |
| SRS | FR-60 |

## Story

As a Job Seeker, I want an advanced search mode on the attributes employers define in their postings, so that I can narrow results to exactly what I need.

## Acceptance Criteria

1. **Combine attributes**
   - **Given** I open advanced search
   - **When** I set several attributes such as contract type, work format and education level
   - **Then** only jobs matching all of them are listed
2. **Switch modes**
   - **Given** I am in basic search
   - **When** I switch to advanced search
   - **Then** my keyword is kept

## SRS Traceability

- **FR-60** (SHALL): “The search interface SHALL support both basic (search by single keyword) and advanced search modes based on employer-defined attributes.”

## Notes

- Depends on: [US-071 Basic Keyword Job Search](../Job%20Search%20%26%20Discovery/US-071%20Basic%20Keyword%20Job%20Search.md), [US-063 Set Contract Type, Education Level and Work Format](../Job%20Posting/US-063%20Set%20Contract%20Type%2C%20Education%20Level%20and%20Work%20Format.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
