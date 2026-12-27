# US-156 SMS for Registration Codes and Critical Updates

| Field | Value |
|---|---|
| ID | US-156 |
| Title | SMS for Registration Codes and Critical Updates |
| Actor | Job Seeker |
| Bounded Context | Notification |
| Domain | Notification |
| Domain Type | Generic |
| Priority | Must |
| SRS | FR-156 |

## Story

As a Job Seeker, I want SMS messages, sent through an SMS service provider gateway, for critical and time-sensitive information such as the welcome code at registration, so that I receive urgent information even without internet access.

## Acceptance Criteria

1. **Job seeker registration**
   - **Given** I have registered as a job seeker
   - **When** registration completes
   - **Then** I receive a welcoming SMS with my registration code
2. **Employer registration**
   - **Given** an employer has registered
   - **When** registration completes
   - **Then** the registered mobile number receives a welcoming SMS with a code
3. **Password reset**
   - **Given** I asked to reset my password
   - **When** the request is accepted
   - **Then** I receive an SMS for resetting the password
4. **Gateway failure**
   - **Given** the SMS gateway does not accept a message
   - **When** sending fails
   - **Then** the failure is logged with its delivery status

## SRS Traceability

- **FR-156** (SHALL): “The system SHALL provide SMS notifications for critical updates and time- sensitive information (byt the integration with SMS service providers (gateway)). Such as welcoming SMS with a code for user registration, employer registration, and SMS for resetting the password.”

## Notes

- Applies to employers as well; the job seeker is the example actor.
- Open question: the SMS gateway provider is not named.
- Depends on: [US-160 Track and Log SMS Delivery](../Notification/US-160%20Track%20and%20Log%20SMS%20Delivery.md).
- Needed by: [US-002 Job Seeker Account Activation by Mobile](../Identity%20%26%20Access/US-002%20Job%20Seeker%20Account%20Activation%20by%20Mobile.md), [US-016 Employer Account Activation by OTP](../Identity%20%26%20Access/US-016%20Employer%20Account%20Activation%20by%20OTP.md), [US-157 Reset Forgotten Password by SMS](../Identity%20%26%20Access/US-157%20Reset%20Forgotten%20Password%20by%20SMS.md), [US-158 Opt In to SMS Notifications](../Notification/US-158%20Opt%20In%20to%20SMS%20Notifications.md), [US-159 Limit SMS to Essential Communications](../Notification/US-159%20Limit%20SMS%20to%20Essential%20Communications.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
