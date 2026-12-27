# US-167 FAQ and Help Centre by Topic and Role

| Field | Value |
|---|---|
| ID | US-167 |
| Title | FAQ and Help Centre by Topic and Role |
| Actor | Job Seeker |
| Bounded Context | Content & Help Center |
| Domain | Content Management |
| Domain Type | Generic |
| Priority | Must |
| SRS | FR-167, FR-168 |

## Story

As a Job Seeker, I want a comprehensive FAQ and help centre organised by topic and user role, so that I can find answers that apply to me.

## Acceptance Criteria

1. **By role**
   - **Given** I am a job seeker
   - **When** I open the help centre
   - **Then** help for job seekers is shown first
2. **By topic**
   - **Given** I am in the help centre
   - **When** I choose a topic
   - **Then** the FAQ entries and articles for that topic are listed

## SRS Traceability

- **FR-167** (SHALL): “The system SHALL provide a comprehensive FAQ and help center. In addition, list of laws, regulations and contract types regulations.”
- **FR-168** (SHALL): “The system SHALL organize help content by topic and user role for easy navigation.”

## Notes

- Employers and partners have their own role sections.
- Depends on: [US-171 Update Help Content](../Content%20%26%20Help%20Center/US-171%20Update%20Help%20Content.md).
- Needed by: [US-168 Laws, Regulations and Contract Types Library](../Content%20%26%20Help%20Center/US-168%20Laws%2C%20Regulations%20and%20Contract%20Types%20Library.md), [US-169 Search Help Content](../Content%20%26%20Help%20Center/US-169%20Search%20Help%20Content.md), [US-170 Context-Sensitive Help](../Content%20%26%20Help%20Center/US-170%20Context-Sensitive%20Help.md), [US-172 Rate Help Content](../Content%20%26%20Help%20Center/US-172%20Rate%20Help%20Content.md), [US-173 Guided Tours for New Users](../Content%20%26%20Help%20Center/US-173%20Guided%20Tours%20for%20New%20Users.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
