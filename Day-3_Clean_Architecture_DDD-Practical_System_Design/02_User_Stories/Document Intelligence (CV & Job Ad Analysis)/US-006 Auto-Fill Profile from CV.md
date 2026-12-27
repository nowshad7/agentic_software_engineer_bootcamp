# US-006 Auto-Fill Profile from CV

| Field | Value |
|---|---|
| ID | US-006 |
| Title | Auto-Fill Profile from CV |
| Actor | Job Seeker |
| Bounded Context | Document Intelligence (CV & Job Ad Analysis) |
| Domain | AI Job Matching & Recommendation |
| Domain Type | Core |
| Priority | Must |
| SRS | FR-05, FR-79, FR-80 |

## Story

As a Job Seeker, I want the platform to send my uploaded CV to the AI engine, extract my information and add it to my profile, so that I do not have to type my CV again.

## Acceptance Criteria

1. **Extract the listed information**
   - **Given** I have uploaded a CV
   - **When** the AI engine parses it
   - **Then** personal details, contact information, education history, work experience, skills, certifications and achievements are extracted
   - **And** the extracted information is added to my profile for my review
2. **Missing information is not invented**
   - **Given** my CV has no certifications section
   - **When** the AI engine parses it
   - **Then** the certifications field is left empty, not filled with a guess
3. **Parsing fails**
   - **Given** the AI engine cannot read my CV
   - **When** parsing ends
   - **Then** my CV stays uploaded
   - **And** I am told to complete my profile with the stepwise form

## SRS Traceability

- **FR-05** (SHALL): “The system SHALL offer the CV to AI engine to automatically extract information from uploaded resumes/CVs using AI parsing technology and add the extracted information to the profile.”
- **FR-79** (SHALL): “The system SHALL implement AI-powered resume parsing to extract structured information from uploaded documents.”
- **FR-80** (SHALL): “The system SHALL extract the following information from resumes: personal details, contact information, education history, work experience, skills, certifications, and achievements.”

## Notes

- Assumption: extracted data stays a draft until I review it (see the review story).
- Depends on: [US-005 Upload CV](../Job%20Seeker%20Profile/US-005%20Upload%20CV.md).
- Needed by: [US-091 Parse Arabic and English CVs](../Document%20Intelligence%20%28CV%20%26%20Job%20Ad%20Analysis%29/US-091%20Parse%20Arabic%20and%20English%20CVs.md), [US-092 Standardise Skills from CVs](../Document%20Intelligence%20%28CV%20%26%20Job%20Ad%20Analysis%29/US-092%20Standardise%20Skills%20from%20CVs.md), [US-093 Confidence Scores for Extracted CV Data](../Document%20Intelligence%20%28CV%20%26%20Job%20Ad%20Analysis%29/US-093%20Confidence%20Scores%20for%20Extracted%20CV%20Data.md), [US-094 Review and Correct Parsed CV Data](../Document%20Intelligence%20%28CV%20%26%20Job%20Ad%20Analysis%29/US-094%20Review%20and%20Correct%20Parsed%20CV%20Data.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
