# US-016 Employer Account Activation by OTP

| Field | Value |
|---|---|
| ID | US-016 |
| Title | Employer Account Activation by OTP |
| Actor | Employer |
| Bounded Context | Identity & Access |
| Domain | Identity & Access Management |
| Domain Type | Generic |
| Priority | Must |
| SRS | FR-14 |

## Story

As an Employer, I want to activate my employer account with a one-time password (OTP) sent to my registered mobile number, so that only the holder of the company's mobile number can open the account.

## Acceptance Criteria

1. **Correct OTP**
   - **Given** my employer account is not yet activated
   - **When** I enter the OTP sent to the registered mobile number
   - **Then** the account becomes active
2. **Wrong OTP**
   - **Given** my employer account is not yet activated
   - **When** I enter a wrong OTP
   - **Then** the account stays inactive
   - **And** I am told the OTP is wrong
3. **Activation required**
   - **Given** my employer account is not yet activated
   - **When** I try to post a job
   - **Then** I am asked to activate the account first

## SRS Traceability

- **FR-14** (SHALL): “The system SHALL require account activation through a one-time password (OTP) sent to the registered mobile number.”

## Notes

- Open question: OTP length, lifetime and resend limits are not stated.
- Depends on: [US-015 Employer Registration Level 1 Company Identity](../Employer%20Account%20%26%20Company%20Profile/US-015%20Employer%20Registration%20Level%201%20Company%20Identity.md), [US-156 SMS for Registration Codes and Critical Updates](../Notification/US-156%20SMS%20for%20Registration%20Codes%20and%20Critical%20Updates.md).
- Needed by: [US-017 Employer Registration Level 2 Company Details](../Employer%20Account%20%26%20Company%20Profile/US-017%20Employer%20Registration%20Level%202%20Company%20Details.md), [US-062 Create Job Posting with Title, Summary and Skills](../Job%20Posting/US-062%20Create%20Job%20Posting%20with%20Title%2C%20Summary%20and%20Skills.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
