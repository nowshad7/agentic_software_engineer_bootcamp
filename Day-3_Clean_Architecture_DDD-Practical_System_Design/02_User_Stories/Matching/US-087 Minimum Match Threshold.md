# US-087 Minimum Match Threshold

| Field | Value |
|---|---|
| ID | US-087 |
| Title | Minimum Match Threshold |
| Actor | MoL / PEF Administrator |
| Bounded Context | Matching |
| Domain | AI Job Matching & Recommendation |
| Domain Type | Core |
| Priority | Must |
| SRS | FR-75 |

## Story

As a MoL / PEF Administrator, I want to define and adjust a minimum match threshold (for example 60%) that decides which matches are shown to users, so that users only see matches that are good enough to act on.

## Acceptance Criteria

1. **Set the threshold**
   - **Given** I am an authorised administrator
   - **When** I set the minimum match threshold to 60%
   - **Then** the value is saved
2. **Below the threshold**
   - **Given** the threshold is 60%
   - **When** a job and a job seeker match at 55%
   - **Then** the match is not shown to either user
3. **At or above the threshold**
   - **Given** the threshold is 60%
   - **When** a job and a job seeker match at 60% or more
   - **Then** the match is shown
4. **Invalid value**
   - **Given** I edit the threshold
   - **When** I enter a value outside 0% to 100%
   - **Then** the value is refused

## SRS Traceability

- **FR-75** (SHALL): “The system SHALL allow administrators to define and adjust a minimum match threshold (e.g., 60%) that determines which job matches are displayed to users.”

## Notes

- Depends on: [US-084 Calculate Match Score](../Matching/US-084%20Calculate%20Match%20Score.md), [US-047 Audit Log of Administrative Actions](../Administration%20%26%20Moderation/US-047%20Audit%20Log%20of%20Administrative%20Actions.md).
- Needed by: [US-077 Recommended Jobs on Login](../Recommendation/US-077%20Recommended%20Jobs%20on%20Login.md), [US-085 Top-Matching Candidate Shortlist per Job](../Matching/US-085%20Top-Matching%20Candidate%20Shortlist%20per%20Job.md), [US-088 Ranked Matching Jobs for Job Seeker](../Matching/US-088%20Ranked%20Matching%20Jobs%20for%20Job%20Seeker.md), [US-089 Reverse Match of Job Seekers for a Posting](../Matching/US-089%20Reverse%20Match%20of%20Job%20Seekers%20for%20a%20Posting.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
