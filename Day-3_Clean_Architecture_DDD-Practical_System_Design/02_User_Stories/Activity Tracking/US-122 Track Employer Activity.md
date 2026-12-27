# US-122 Track Employer Activity

| Field | Value |
|---|---|
| ID | US-122 |
| Title | Track Employer Activity |
| Actor | MoL / PEF Administrator |
| Bounded Context | Activity Tracking |
| Domain | Labour Market Intelligence |
| Domain Type | Supporting |
| Priority | Must |
| SRS | FR-115, FR-117 |

## Story

As a MoL / PEF Administrator, I want employer activities recorded, including job postings and candidate searches, so that employer behaviour can be analysed and reported.

## Acceptance Criteria

1. **Job postings**
   - **Given** an employer creates, edits or changes the status of a posting
   - **When** the action completes
   - **Then** an activity record is stored
2. **Candidate searches**
   - **Given** an employer searches the candidate database
   - **When** the search runs
   - **Then** an activity record is stored with the search criteria and time

## SRS Traceability

- **FR-115** (SHALL): “The system SHALL track and record user activities for analysis and reporting.”
- **FR-117** (SHALL): “The system SHALL TRACK employer activities including job postings, candidate searches.”

## Notes

- Depends on: [US-062 Create Job Posting with Title, Summary and Skills](../Job%20Posting/US-062%20Create%20Job%20Posting%20with%20Title%2C%20Summary%20and%20Skills.md), [US-101 Search the Candidate Database](../Recommendation/US-101%20Search%20the%20Candidate%20Database.md).
- Needed by: [US-054 Download Registration, Search, Interaction and System Reports](../Labour%20Market%20Analytics/US-054%20Download%20Registration%2C%20Search%2C%20Interaction%20and%20System%20Reports.md), [US-125 Employment Statistics and Key Metrics](../Labour%20Market%20Analytics/US-125%20Employment%20Statistics%20and%20Key%20Metrics.md), [US-134 System Usage Patterns](../System%20Performance%20Monitoring/US-134%20System%20Usage%20Patterns.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
