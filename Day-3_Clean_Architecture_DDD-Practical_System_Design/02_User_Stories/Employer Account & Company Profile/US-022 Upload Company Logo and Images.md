# US-022 Upload Company Logo and Images

| Field | Value |
|---|---|
| ID | US-022 |
| Title | Upload Company Logo and Images |
| Actor | Employer |
| Bounded Context | Employer Account & Company Profile |
| Domain | Employer Management & Verification |
| Domain Type | Supporting |
| Priority | Must |
| SRS | FR-19 |

## Story

As an Employer, I want to upload my company logo and images, so that my company profile looks credible and attractive.

## Acceptance Criteria

1. **Upload a logo**
   - **Given** I am signed in as an employer
   - **When** I upload a logo image
   - **Then** the logo is shown on my company profile and next to my job postings
2. **Upload images**
   - **Given** I am signed in as an employer
   - **When** I upload images
   - **Then** they are shown on my company profile
3. **Replace or remove**
   - **Given** I have uploaded images
   - **When** I replace or remove one
   - **Then** the profile shows the change

## SRS Traceability

- **FR-19** (SHALL): “The system SHALL allow employers to upload company logo, and images to enhance their profile. In addition to documents such as company registration and manage uploaded documents”

## Notes

- Open question: accepted image formats and sizes are not stated.
- Depends on: [US-021 Company Profile Page](../Employer%20Account%20%26%20Company%20Profile/US-021%20Company%20Profile%20Page.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
