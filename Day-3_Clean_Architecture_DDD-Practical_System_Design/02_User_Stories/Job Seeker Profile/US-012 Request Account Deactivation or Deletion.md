# US-012 Request Account Deactivation or Deletion

| Field | Value |
|---|---|
| ID | US-012 |
| Title | Request Account Deactivation or Deletion |
| Actor | Job Seeker |
| Bounded Context | Job Seeker Profile |
| Domain | Job Seeker Profile |
| Domain Type | Supporting |
| Priority | Must |
| SRS | FR-10 |

## Story

As a Job Seeker, I want to request deactivation or deletion of my account, so that I can leave the platform and control what happens to my data.

## Acceptance Criteria

1. **Request deactivation**
   - **Given** my account is active
   - **When** I request deactivation and confirm
   - **Then** my account is deactivated
   - **And** my profile no longer appears in search, matching or recommendations
2. **Request deletion**
   - **Given** my account is active
   - **When** I request deletion and confirm
   - **Then** the deletion request is recorded
   - **And** I am told it has been received
3. **Confirmation required**
   - **Given** I chose deactivate or delete
   - **When** I cancel at the confirmation step
   - **Then** nothing changes on my account

## SRS Traceability

- **FR-10** (SHALL): “The system SHALL provide privacy controls that allow job seekers to set visibility preferences for their profile (public or private), and request account deactivation or deletion.”

## Notes

- Assumption: a confirmation step is inferred.
- Open question: whether deletion is immediate or reviewed by an administrator, and what is kept under the data retention policy (FR-118).
- Depends on: [US-123 Retention Policy for Activity Logs](../Activity%20Tracking/US-123%20Retention%20Policy%20for%20Activity%20Logs.md).
- Needed by: [US-102 Respect Candidate Privacy in Recommendations](../Recommendation/US-102%20Respect%20Candidate%20Privacy%20in%20Recommendations.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
