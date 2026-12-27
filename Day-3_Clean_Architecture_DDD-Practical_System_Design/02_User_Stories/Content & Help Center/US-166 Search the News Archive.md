# US-166 Search the News Archive

| Field | Value |
|---|---|
| ID | US-166 |
| Title | Search the News Archive |
| Actor | Job Seeker |
| Bounded Context | Content & Help Center |
| Domain | Content Management |
| Domain Type | Generic |
| Priority | Must |
| SRS | FR-166 |

## Story

As a Job Seeker, I want an archive of past news and updates that I can search, so that I can find an announcement I saw before.

## Acceptance Criteria

1. **Archive**
   - **Given** articles were published in the past
   - **When** I open the news archive
   - **Then** past articles are listed newest first
2. **Search**
   - **Given** I am in the news archive
   - **When** I search for a word
   - **Then** articles containing it are listed

## SRS Traceability

- **FR-166** (SHALL): “The system SHALL maintain an archive of past news and updates with search functionality.”

## Notes

- Depends on: [US-162 Publish News Articles and Announcements](../Content%20%26%20Help%20Center/US-162%20Publish%20News%20Articles%20and%20Announcements.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
