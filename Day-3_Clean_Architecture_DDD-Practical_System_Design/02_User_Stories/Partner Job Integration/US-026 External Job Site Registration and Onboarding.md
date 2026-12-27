# US-026 External Job Site Registration and Onboarding

| Field | Value |
|---|---|
| ID | US-026 |
| Title | External Job Site Registration and Onboarding |
| Actor | External Job Site |
| Bounded Context | Partner Job Integration |
| Domain | External Job Source Integration |
| Domain Type | Supporting |
| Priority | Must |
| SRS | FR-22 |

## Story

As an External Job Site, I want to register my job site and go through an onboarding process, so that I can send my jobs to the platform.

## Acceptance Criteria

1. **Register**
   - **Given** my job site is not yet a partner
   - **When** I submit the registration form
   - **Then** a partner registration is created and is pending review
2. **Onboarding steps**
   - **Given** my registration is accepted
   - **When** I sign in to the partner area
   - **Then** I am guided through getting API credentials, configuring data mapping and testing in the sandbox

## SRS Traceability

- **FR-22** (SHALL): “The system SHALL provide a registration and onboarding process for external job sites.”

## Notes

- Assumption: MoL or PEF reviews partner registrations, based on FR-97 (integration based on MoL and PEF recommendations).
- Needed by: [US-027 Issue Partner API Key or Token](../Partner%20API%20Access/US-027%20Issue%20Partner%20API%20Key%20or%20Token.md), [US-031 Configure Data Mapping to the Standard Schema](../Partner%20Job%20Integration/US-031%20Configure%20Data%20Mapping%20to%20the%20Standard%20Schema.md), [US-105 Enable Integration for MoL- and PEF-Recommended Job Sites](../Partner%20Job%20Integration/US-105%20Enable%20Integration%20for%20MoL-%20and%20PEF-Recommended%20Job%20Sites.md), [US-108 Push Platform Jobs to External Sites](../Partner%20Job%20Integration/US-108%20Push%20Platform%20Jobs%20to%20External%20Sites.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
