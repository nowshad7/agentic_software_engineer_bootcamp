# US-002 Job Seeker Account Activation by Mobile

| Field | Value |
|---|---|
| ID | US-002 |
| Title | Job Seeker Account Activation by Mobile |
| Actor | Job Seeker |
| Bounded Context | Identity & Access |
| Domain | Identity & Access Management |
| Domain Type | Generic |
| Priority | Must |
| SRS | FR-02 |

## Story

As a Job Seeker, I want to activate my new account with the code sent to my mobile number, so that the platform knows the mobile number is really mine before I use it.

## Acceptance Criteria

1. **Activate with the correct code**
   - **Given** I have registered and my account is not yet activated
   - **When** I enter the activation code sent by SMS to my registered mobile number
   - **Then** my account becomes active
   - **And** I can sign in
2. **Wrong code**
   - **Given** my account is not yet activated
   - **When** I enter a code that does not match the one sent
   - **Then** my account stays inactive
   - **And** I am told the code is wrong
3. **Sign in before activation**
   - **Given** my account is not yet activated
   - **When** I try to sign in
   - **Then** I am asked to activate my account with the mobile code first

## SRS Traceability

- **FR-02** (SHALL): “The system SHALL support account activation by user mobile number”

## Notes

- Assumption: the activation code is delivered by the SMS gateway (FR-156 "welcoming SMS with a code for user registration").
- Open question: code length, expiry time and how many resends are allowed are not stated in the SRS.
- Depends on: [US-001 Job Seeker Self-Registration](../Job%20Seeker%20Profile/US-001%20Job%20Seeker%20Self-Registration.md), [US-156 SMS for Registration Codes and Critical Updates](../Notification/US-156%20SMS%20for%20Registration%20Codes%20and%20Critical%20Updates.md).
- Needed by: [US-055 Sign In with Username and Password](../Identity%20%26%20Access/US-055%20Sign%20In%20with%20Username%20and%20Password.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
