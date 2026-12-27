# US-102 Respect Candidate Privacy in Recommendations

| Field | Value |
|---|---|
| ID | US-102 |
| Title | Respect Candidate Privacy in Recommendations |
| Actor | System |
| Bounded Context | Recommendation |
| Domain | AI Job Matching & Recommendation |
| Domain Type | Core |
| Priority | Must |
| SRS | FR-94 |

## Story

As the System, I want to respect each job seeker's privacy settings when recommending candidates to employers, so that job seekers stay in control of who sees them.

## Acceptance Criteria

1. **Private profile**
   - **Given** a job seeker has set their profile to private
   - **When** candidates are recommended to employers
   - **Then** that job seeker is not recommended
2. **Deactivated account**
   - **Given** a job seeker has deactivated their account
   - **When** candidates are recommended
   - **Then** that job seeker is not recommended

## SRS Traceability

- **FR-94** (SHALL): “The system SHALL respect candidate privacy settings when making recommendations to employers.”

## Notes

- Depends on: [US-011 Set Profile Visibility](../Job%20Seeker%20Profile/US-011%20Set%20Profile%20Visibility.md), [US-012 Request Account Deactivation or Deletion](../Job%20Seeker%20Profile/US-012%20Request%20Account%20Deactivation%20or%20Deletion.md).
- Needed by: [US-025 View Matched Job Seekers and Build Shortlists](../Employer%20Account%20%26%20Company%20Profile/US-025%20View%20Matched%20Job%20Seekers%20and%20Build%20Shortlists.md), [US-085 Top-Matching Candidate Shortlist per Job](../Matching/US-085%20Top-Matching%20Candidate%20Shortlist%20per%20Job.md), [US-089 Reverse Match of Job Seekers for a Posting](../Matching/US-089%20Reverse%20Match%20of%20Job%20Seekers%20for%20a%20Posting.md), [US-098 Candidate Recommendations for a Job Posting](../Recommendation/US-098%20Candidate%20Recommendations%20for%20a%20Job%20Posting.md), [US-101 Search the Candidate Database](../Recommendation/US-101%20Search%20the%20Candidate%20Database.md), [US-104 Save Candidates to a Talent Pool](../Recommendation/US-104%20Save%20Candidates%20to%20a%20Talent%20Pool.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
