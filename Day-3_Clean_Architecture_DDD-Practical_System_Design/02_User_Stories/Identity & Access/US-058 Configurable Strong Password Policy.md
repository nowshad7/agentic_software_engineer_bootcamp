# US-058 Configurable Strong Password Policy

| Field | Value |
|---|---|
| ID | US-058 |
| Title | Configurable Strong Password Policy |
| Actor | MoL / PEF Administrator |
| Bounded Context | Identity & Access |
| Domain | Identity & Access Management |
| Domain Type | Generic |
| Priority | Must |
| SRS | FR-50 |

## Story

As a MoL / PEF Administrator, I want to configure the strong password policy parameters, so that every account is protected by passwords that meet our security standard.

## Acceptance Criteria

1. **Configure**
   - **Given** I am an authorised administrator
   - **When** I set password parameters such as minimum length and required character types
   - **Then** the policy is saved
2. **Enforced on set and change**
   - **Given** a policy is in force
   - **When** any user sets or changes a password that breaks it
   - **Then** the password is refused
   - **And** the broken rules are shown

## SRS Traceability

- **FR-50** (SHALL): “The system SHALL enforce strong password policies with configurable parameters.”

## Notes

- Assumption: example parameters (length, character types); the SRS says only "configurable parameters".
- Depends on: [US-048 Define and Update System Settings](../Administration%20%26%20Moderation/US-048%20Define%20and%20Update%20System%20Settings.md).
- Needed by: [US-001 Job Seeker Self-Registration](../Job%20Seeker%20Profile/US-001%20Job%20Seeker%20Self-Registration.md), [US-157 Reset Forgotten Password by SMS](../Identity%20%26%20Access/US-157%20Reset%20Forgotten%20Password%20by%20SMS.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
