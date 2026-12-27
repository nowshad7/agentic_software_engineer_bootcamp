# US-025 View Matched Job Seekers and Build Shortlists

| Field | Value |
|---|---|
| ID | US-025 |
| Title | View Matched Job Seekers and Build Shortlists |
| Actor | Employer |
| Bounded Context | Employer Account & Company Profile |
| Domain | Employer Management & Verification |
| Domain Type | Supporting |
| Priority | Must |
| SRS | FR-20 |

## Story

As an Employer, I want to view matched job seekers for my postings on my dashboard and create shortlists of interested or qualified candidates, so that I can focus on the best candidates.

## Acceptance Criteria

1. **View matched job seekers**
   - **Given** a posting of mine is active
   - **When** I open its matched job seekers from the dashboard
   - **Then** the job seekers are listed ranked by match percentage
2. **Add to shortlist**
   - **Given** I am viewing matched job seekers
   - **When** I add one to a shortlist as interested or qualified
   - **Then** the candidate appears on that shortlist
3. **Remove from shortlist**
   - **Given** a candidate is on my shortlist
   - **When** I remove them
   - **Then** they no longer appear on it

## SRS Traceability

- **FR-20** (SHALL): “The system SHALL provide a dashboard for employers to manage job postings, view matched job seekers, create shortlists of interested or qualified candidates, and track key metrics.”

## Notes

- Depends on: [US-089 Reverse Match of Job Seekers for a Posting](../Matching/US-089%20Reverse%20Match%20of%20Job%20Seekers%20for%20a%20Posting.md), [US-085 Top-Matching Candidate Shortlist per Job](../Matching/US-085%20Top-Matching%20Candidate%20Shortlist%20per%20Job.md), [US-102 Respect Candidate Privacy in Recommendations](../Recommendation/US-102%20Respect%20Candidate%20Privacy%20in%20Recommendations.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
