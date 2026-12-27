# US-055 Sign In with Username and Password

| Field | Value |
|---|---|
| ID | US-055 |
| Title | Sign In with Username and Password |
| Actor | Job Seeker |
| Bounded Context | Identity & Access |
| Domain | Identity & Access Management |
| Domain Type | Generic |
| Priority | Must |
| SRS | FR-49 |

## Story

As a Job Seeker, I want to sign in securely with my username and password, so that only I can use my account.

## Acceptance Criteria

1. **Correct credentials**
   - **Given** my account is active
   - **When** I sign in with my username and password
   - **Then** I am signed in to my account
2. **Wrong credentials**
   - **Given** my account is active
   - **When** I sign in with a wrong password
   - **Then** I am not signed in
   - **And** the message does not reveal whether the username or the password was wrong
3. **Attempt logged**
   - **Given** anyone tries to sign in
   - **When** the attempt ends
   - **Then** it is written to the access log

## SRS Traceability

- **FR-49** (SHALL): “The system SHALL implement secure authentication mechanisms including username/password, email verification, and multi-factor authentication options.”

## Notes

- Applies to every user role, not only job seekers.
- Open question: whether the username is the email, the mobile number or either.
- Depends on: [US-002 Job Seeker Account Activation by Mobile](../Identity%20%26%20Access/US-002%20Job%20Seeker%20Account%20Activation%20by%20Mobile.md), [US-061 Access Logs for Security Monitoring](../Identity%20%26%20Access/US-061%20Access%20Logs%20for%20Security%20Monitoring.md).
- Needed by: [US-057 Multi-Factor Authentication](../Identity%20%26%20Access/US-057%20Multi-Factor%20Authentication.md), [US-079 Prompt Guest to Register or Log In](../Job%20Search%20%26%20Discovery/US-079%20Prompt%20Guest%20to%20Register%20or%20Log%20In.md), [US-080 Save Jobs to Favourites and Interested List](../Job%20Search%20%26%20Discovery/US-080%20Save%20Jobs%20to%20Favourites%20and%20Interested%20List.md), [US-121 Track Job Seeker Activity](../Activity%20Tracking/US-121%20Track%20Job%20Seeker%20Activity.md), [US-148 Email Notification Preferences and Digest](../Notification/US-148%20Email%20Notification%20Preferences%20and%20Digest.md), [US-151 In-App Notification Centre and History](../Notification/US-151%20In-App%20Notification%20Centre%20and%20History.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
