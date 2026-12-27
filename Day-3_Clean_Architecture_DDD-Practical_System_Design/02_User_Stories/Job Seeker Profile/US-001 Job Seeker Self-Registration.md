# US-001 Job Seeker Self-Registration

| Field | Value |
|---|---|
| ID | US-001 |
| Title | Job Seeker Self-Registration |
| Actor | Job Seeker |
| Bounded Context | Job Seeker Profile |
| Domain | Job Seeker Profile |
| Domain Type | Supporting |
| Priority | Must |
| SRS | FR-01, FR-03 |

## Story

As a Job Seeker, I want to register myself with my first and last name, email, mobile number, password and gender (onboarding Level 1), so that I get my own account and can start building a profile without help from MoL or PEF staff.

## Acceptance Criteria

1. **Register with the Level 1 data**
   - **Given** I have no account and I open the job seeker self-registration form
   - **When** I submit my first name, last name, email, mobile number, password and gender
   - **Then** a job seeker account is created in a not-yet-activated state
   - **And** an activation code is sent to the mobile number I gave
2. **Level 1 fields are required**
   - **Given** I am on the self-registration form
   - **When** I submit it with any of first name, last name, email, mobile number, password or gender missing
   - **Then** no account is created
   - **And** each missing field is named in the error message
3. **Password meets the password policy**
   - **Given** the configured password policy is in force
   - **When** I enter a password that breaks one of its rules
   - **Then** registration is refused
   - **And** the rules the password broke are shown
4. **Email or mobile number already in use**
   - **Given** an account already exists with my email or mobile number
   - **When** I try to register with that email or mobile number
   - **Then** registration is refused with a message that the email or mobile number is already registered

## SRS Traceability

- **FR-01** (SHALL): “The system SHALL provide a self-registration process for job seekers.”
- **FR-03** (SHALL): “The system SHALL collect the following information from job seekers through a multi-level onboarding process (via mobile/email): Level 1: First and last name, email, mobile number, password, gender; Level 2: Education, work experience, skills, training, certificates, recent salary (optional), current address, permanent address/residence; Level 3 (optional): Social media links (e.g., LinkedIn, IEEE, X), personal statement, bio”

## Notes

- Assumption: an email or mobile number can belong to only one account; the SRS does not say so.
- Open question: FR-03 says onboarding is "via mobile/email". Confirm whether this means a mobile-friendly web form, an email invitation link, or both.
- Depends on: [US-058 Configurable Strong Password Policy](../Identity%20%26%20Access/US-058%20Configurable%20Strong%20Password%20Policy.md).
- Needed by: [US-002 Job Seeker Account Activation by Mobile](../Identity%20%26%20Access/US-002%20Job%20Seeker%20Account%20Activation%20by%20Mobile.md), [US-003 Job Seeker Onboarding Level 2 Professional Details](../Job%20Seeker%20Profile/US-003%20Job%20Seeker%20Onboarding%20Level%202%20Professional%20Details.md), [US-005 Upload CV](../Job%20Seeker%20Profile/US-005%20Upload%20CV.md), [US-007 Build Profile with Stepwise Form](../Job%20Seeker%20Profile/US-007%20Build%20Profile%20with%20Stepwise%20Form.md), [US-011 Set Profile Visibility](../Job%20Seeker%20Profile/US-011%20Set%20Profile%20Visibility.md), [US-014 Upload Job Seeker Supplementary Documents](../Job%20Seeker%20Profile/US-014%20Upload%20Job%20Seeker%20Supplementary%20Documents.md), [US-042 Add and Manage Job Seekers, Employers and Job Offerings](../Administration%20%26%20Moderation/US-042%20Add%20and%20Manage%20Job%20Seekers%2C%20Employers%20and%20Job%20Offerings.md), [US-056 Verify Email Address](../Identity%20%26%20Access/US-056%20Verify%20Email%20Address.md), [US-079 Prompt Guest to Register or Log In](../Job%20Search%20%26%20Discovery/US-079%20Prompt%20Guest%20to%20Register%20or%20Log%20In.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
