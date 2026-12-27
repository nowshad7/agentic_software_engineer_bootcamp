# US-057 Multi-Factor Authentication

| Field | Value |
|---|---|
| ID | US-057 |
| Title | Multi-Factor Authentication |
| Actor | Job Seeker |
| Bounded Context | Identity & Access |
| Domain | Identity & Access Management |
| Domain Type | Generic |
| Priority | Must |
| SRS | FR-49 |

## Story

As a Job Seeker, I want to turn on multi-factor authentication for my account, so that my account is protected even if my password is stolen.

## Acceptance Criteria

1. **Turn on MFA**
   - **Given** I am signed in
   - **When** I turn on multi-factor authentication
   - **Then** future sign-ins ask for a second factor after the password
2. **Second factor required**
   - **Given** MFA is on
   - **When** I enter the right password but a wrong second factor
   - **Then** I am not signed in

## SRS Traceability

- **FR-49** (SHALL): “The system SHALL implement secure authentication mechanisms including username/password, email verification, and multi-factor authentication options.”

## Notes

- FR-49 says "multi-factor authentication options"; NFR-22 makes MFA mandatory for administrative accounts (outside the FR scope of this set).
- Open question: which second factors are offered (SMS code, authenticator app).
- Depends on: [US-055 Sign In with Username and Password](../Identity%20%26%20Access/US-055%20Sign%20In%20with%20Username%20and%20Password.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
