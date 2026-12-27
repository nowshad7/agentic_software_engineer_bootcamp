# US-098 Candidate Recommendations for a Job Posting

| Field | Value |
|---|---|
| ID | US-098 |
| Title | Candidate Recommendations for a Job Posting |
| Actor | Employer |
| Bounded Context | Recommendation |
| Domain | AI Job Matching & Recommendation |
| Domain Type | Core |
| Priority | Must |
| SRS | FR-86, FR-90 |

## Story

As an Employer, I want suitable job seekers recommended for my job postings, based on the job requirements and matching criteria, so that I find good candidates without searching for them.

## Acceptance Criteria

1. **Recommendations shown**
   - **Given** my posting is active
   - **When** I open its candidate recommendations
   - **Then** suitable job seekers are recommended based on its requirements and the matching criteria
2. **New candidates**
   - **Given** a new job seeker matching my posting registers
   - **When** recommendations are next generated
   - **Then** the job seeker can appear in my recommendations

## SRS Traceability

- **FR-86** (SHALL): “The system SHALL recommend suitable job seekers to employers based on job requirements and matching criteria.”
- **FR-90** (SHALL): “The system SHALL provide employers with candidate recommendations for their job postings.”

## Notes

- Depends on: [US-089 Reverse Match of Job Seekers for a Posting](../Matching/US-089%20Reverse%20Match%20of%20Job%20Seekers%20for%20a%20Posting.md), [US-102 Respect Candidate Privacy in Recommendations](../Recommendation/US-102%20Respect%20Candidate%20Privacy%20in%20Recommendations.md).
- Needed by: [US-099 Candidate Ranking with Strengths and Gaps](../Recommendation/US-099%20Candidate%20Ranking%20with%20Strengths%20and%20Gaps.md), [US-100 Minimum Qualification Threshold for Candidates](../Recommendation/US-100%20Minimum%20Qualification%20Threshold%20for%20Candidates.md), [US-103 Candidate Availability, Salary and Fit Insights](../Recommendation/US-103%20Candidate%20Availability%2C%20Salary%20and%20Fit%20Insights.md), [US-104 Save Candidates to a Talent Pool](../Recommendation/US-104%20Save%20Candidates%20to%20a%20Talent%20Pool.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
