# US-031 Configure Data Mapping to the Standard Schema

| Field | Value |
|---|---|
| ID | US-031 |
| Title | Configure Data Mapping to the Standard Schema |
| Actor | External Job Site |
| Bounded Context | Partner Job Integration |
| Domain | External Job Source Integration |
| Domain Type | Supporting |
| Priority | Must |
| SRS | FR-25 |

## Story

As an External Job Site, I want to get the platform's standard schema and configure how my fields map to it, so that my jobs integrate successfully even though my data structure is different.

## Acceptance Criteria

1. **Get the standard schema**
   - **Given** I am an onboarded partner
   - **When** I open data mapping
   - **Then** the platform's standard job schema is shown with its fields
2. **Map fields**
   - **Given** I see the standard schema
   - **When** I map each of my fields to a platform field and save
   - **Then** the mapping is applied to my following submissions
3. **Required fields unmapped**
   - **Given** a required platform field has no mapping
   - **When** I try to save the mapping
   - **Then** the save is refused and the unmapped required fields are named

## SRS Traceability

- **FR-25** (SHALL): “The system SHALL allow external job sites to configure data mapping between their system and the platform, provide the sites with the standard schema to successfully integrate with the platform”

## Notes

- Depends on: [US-026 External Job Site Registration and Onboarding](../Partner%20Job%20Integration/US-026%20External%20Job%20Site%20Registration%20and%20Onboarding.md), [US-066 Store Job Data in Schema.org JobPosting Form](../Job%20Posting/US-066%20Store%20Job%20Data%20in%20Schema.org%20JobPosting%20Form.md).
- Needed by: [US-029 Push a Job via the Push API](../Partner%20Job%20Integration/US-029%20Push%20a%20Job%20via%20the%20Push%20API.md), [US-106 Transform Partner Jobs to the Platform Standard](../Partner%20Job%20Integration/US-106%20Transform%20Partner%20Jobs%20to%20the%20Platform%20Standard.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
