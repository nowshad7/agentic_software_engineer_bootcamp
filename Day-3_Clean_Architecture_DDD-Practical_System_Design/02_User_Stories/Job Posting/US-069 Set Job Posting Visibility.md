# US-069 Set Job Posting Visibility

| Field | Value |
|---|---|
| ID | US-069 |
| Title | Set Job Posting Visibility |
| Actor | Employer |
| Bounded Context | Job Posting |
| Domain | Job Posting & Discovery |
| Domain Type | Supporting |
| Priority | Must |
| SRS | FR-57 |

## Story

As an Employer, I want to set a posting's visibility to public, private or targeted, so that I control who sees each job.

## Acceptance Criteria

1. **Public**
   - **Given** my posting is public
   - **When** anyone browses or searches jobs
   - **Then** the posting can appear
2. **Private**
   - **Given** my posting is private
   - **When** a job seeker searches
   - **Then** the posting does not appear in search results
3. **Targeted**
   - **Given** my posting is targeted
   - **When** job seekers outside the target browse jobs
   - **Then** the posting is not shown to them

## SRS Traceability

- **FR-57** (SHALL): “The system SHALL allow employers to manage their job postings by editing job details, extending application deadlines, and set job posting visibility (public, private, or targeted) posts when necessary.”

## Notes

- Open question: who can see a private posting and how a targeted audience is defined are not stated.
- Depends on: [US-062 Create Job Posting with Title, Summary and Skills](../Job%20Posting/US-062%20Create%20Job%20Posting%20with%20Title%2C%20Summary%20and%20Skills.md).
- Needed by: [US-021 Company Profile Page](../Employer%20Account%20%26%20Company%20Profile/US-021%20Company%20Profile%20Page.md), [US-071 Basic Keyword Job Search](../Job%20Search%20%26%20Discovery/US-071%20Basic%20Keyword%20Job%20Search.md), [US-078 Guest Browsing of Job Listings](../Job%20Search%20%26%20Discovery/US-078%20Guest%20Browsing%20of%20Job%20Listings.md), [US-108 Push Platform Jobs to External Sites](../Partner%20Job%20Integration/US-108%20Push%20Platform%20Jobs%20to%20External%20Sites.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
