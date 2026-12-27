# US-062 Create Job Posting with Title, Summary and Skills

| Field | Value |
|---|---|
| ID | US-062 |
| Title | Create Job Posting with Title, Summary and Skills |
| Actor | Employer |
| Bounded Context | Job Posting |
| Domain | Job Posting & Discovery |
| Domain Type | Supporting |
| Priority | Must |
| SRS | FR-54, FR-55 |

## Story

As an Employer, I want to create a job listing through a structured form with job title, summary and required skills, entering skills by file upload or copy/paste, so that my job is captured in a consistent structure that can be matched.

## Acceptance Criteria

1. **Create a draft**
   - **Given** I am an active employer
   - **When** I fill in job title, summary and required skills and save
   - **Then** the job posting is saved with status draft
2. **Skills by copy/paste**
   - **Given** I am entering required skills
   - **When** I paste a list of skills
   - **Then** each skill is captured and matched to the skills list where possible
3. **Skills by file upload**
   - **Given** I am entering required skills
   - **When** I upload a file containing the job requirements
   - **Then** the required skills are extracted into the form for me to confirm
4. **Publish**
   - **Given** my draft has all required fields
   - **When** I publish it
   - **Then** its status becomes active

## SRS Traceability

- **FR-54** (SHALL): “The system SHALL provide a structured job posting form for employers to create job listings.”
- **FR-55** (SHALL): “The system SHALL provide a structured job posting form that allows employers to add new job opportunities with the following fields: Job title, summary, and required skills (with support for file upload or copy/paste input); Contract type (e.g., full-time, part-time, training, project-based); Required education level; Application deadline with an optional auto-close feature; Work format selection (Physical with employment location, Online, or Hybrid); Gender, number of employees, etc; Required languages and proficiency levels; Link to the job if available.; More detailed features on the job post to be provided.”

## Notes

- Assumption: extracting skills from an uploaded file uses the job description analysis (FR-74).
- Open question: which fields are mandatory to publish is not stated.
- Depends on: [US-016 Employer Account Activation by OTP](../Identity%20%26%20Access/US-016%20Employer%20Account%20Activation%20by%20OTP.md), [US-067 Use Standard Job Categories, Skills and Qualifications](../Skills%20%26%20Occupation%20Taxonomy/US-067%20Use%20Standard%20Job%20Categories%2C%20Skills%20and%20Qualifications.md), [US-086 Analyse Job Descriptions for Key Attributes](../Document%20Intelligence%20%28CV%20%26%20Job%20Ad%20Analysis%29/US-086%20Analyse%20Job%20Descriptions%20for%20Key%20Attributes.md).
- Needed by: [US-024 Employer Dashboard for Postings and Metrics](../Employer%20Account%20%26%20Company%20Profile/US-024%20Employer%20Dashboard%20for%20Postings%20and%20Metrics.md), [US-042 Add and Manage Job Seekers, Employers and Job Offerings](../Administration%20%26%20Moderation/US-042%20Add%20and%20Manage%20Job%20Seekers%2C%20Employers%20and%20Job%20Offerings.md), [US-063 Set Contract Type, Education Level and Work Format](../Job%20Posting/US-063%20Set%20Contract%20Type%2C%20Education%20Level%20and%20Work%20Format.md), [US-064 Set Application Deadline with Auto-Close](../Job%20Posting/US-064%20Set%20Application%20Deadline%20with%20Auto-Close.md), [US-065 Add Gender, Headcount, Languages and Job Link](../Job%20Posting/US-065%20Add%20Gender%2C%20Headcount%2C%20Languages%20and%20Job%20Link.md), [US-066 Store Job Data in Schema.org JobPosting Form](../Job%20Posting/US-066%20Store%20Job%20Data%20in%20Schema.org%20JobPosting%20Form.md), [US-068 Edit Job Details and Extend Deadline](../Job%20Posting/US-068%20Edit%20Job%20Details%20and%20Extend%20Deadline.md), [US-069 Set Job Posting Visibility](../Job%20Posting/US-069%20Set%20Job%20Posting%20Visibility.md), [US-082 Manage Job Posting Status](../Job%20Posting/US-082%20Manage%20Job%20Posting%20Status.md), [US-122 Track Employer Activity](../Activity%20Tracking/US-122%20Track%20Employer%20Activity.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
