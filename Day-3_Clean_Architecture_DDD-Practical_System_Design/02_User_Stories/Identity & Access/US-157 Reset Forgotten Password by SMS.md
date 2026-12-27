# US-157 Reset Forgotten Password by SMS

| Field | Value |
|---|---|
| ID | US-157 |
| Title | Reset Forgotten Password by SMS |
| Actor | Job Seeker |
| Bounded Context | Identity & Access |
| Domain | Identity & Access Management |
| Domain Type | Generic |
| Priority | Must |
| SRS | FR-156 |

## Story

As a Job Seeker, I want to reset my forgotten password with a code sent by SMS to my registered mobile number, so that I can get back into my account on my own.

## Acceptance Criteria

1. **Request reset**
   - **Given** I forgot my password
   - **When** I request a reset with my registered mobile number
   - **Then** an SMS for resetting the password is sent to that number
2. **Set new password**
   - **Given** I received the reset SMS
   - **When** I enter its code and a new password that meets the password policy
   - **Then** my password is changed
   - **And** the old password no longer works
3. **Unknown number**
   - **Given** I request a reset
   - **When** the mobile number is not registered
   - **Then** the response does not reveal whether the number is registered

## SRS Traceability

- **FR-156** (SHALL): “The system SHALL provide SMS notifications for critical updates and time- sensitive information (byt the integration with SMS service providers (gateway)). Such as welcoming SMS with a code for user registration, employer registration, and SMS for resetting the password.”

## Notes

- FR-156 names "SMS for resetting the password"; the reset flow itself is inferred (assumption).
- Applies to employers as well.
- Bounded Contexts.xlsx lists FR-156 under Notification. The SMS delivery stays there (see the SMS story); the reset of the credential belongs to Identity & Access, matching context map row 21 ("password reset OTP" event to Notification).
- Depends on: [US-156 SMS for Registration Codes and Critical Updates](../Notification/US-156%20SMS%20for%20Registration%20Codes%20and%20Critical%20Updates.md), [US-058 Configurable Strong Password Policy](../Identity%20%26%20Access/US-058%20Configurable%20Strong%20Password%20Policy.md).
- Needed by: [US-044 Reset User Account Credentials](../Administration%20%26%20Moderation/US-044%20Reset%20User%20Account%20Credentials.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
