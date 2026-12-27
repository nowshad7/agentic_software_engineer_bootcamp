# Technical Design: Identity & Access

| Field | Value |
|---|---|
| Bounded Context | Identity & Access |
| Domain | Identity & Access Management (Generic) |
| SRS | section 3.1.5 (and 3.1.1 FR-02, 3.1.2 FR-14); FR-02, FR-14, FR-49 to FR-53 |
| Key aggregates / entities (Context Map) | UserAccount (root), Role, Permission, Session, OtpChallenge, AccessLog |
| User stories | 10 (10 Must = SRS SHALL, Phase 1; 0 Should = SRS SHOULD, Phase 2) |
| Domain events owned | 14 (6 integration events) |
| Events consumed from other contexts | 8 |
| Module / message prefix | `identity-access` |

_Sources: Annex A SRS (Sections 3 to 6), `01_Context_Map/Bounded Contexts.md`, `03_Event_Storming/Event Storming.xlsx`, `02_User_Stories/Identity & Access/`. Conventions shared by every context are in [the Technical Design README](../README.md). Anything not stated in those sources is marked **Assumption**._

## 1. Purpose and scope

**Responsibility.** Identity & Access owns user accounts and access:

- account activation by mobile OTP for job seekers (FR-02) and employers (FR-14);
- username and password sign-in, email verification and multi-factor authentication (FR-49);
- configurable password policy (FR-50) and role-based access control (FR-51);
- sessions with configurable timeouts (FR-52);
- access logs (FR-53);
- password reset by SMS (FR-156).

It also enforces the account decisions made in Administration & Moderation and Job Seeker Profile: approve, ban, deactivate, delete.

**Domain and type.** It belongs to Identity & Access Management, a **Generic** domain. **Adopt an identity provider; do not build one** (Context Map).

- This design keeps only a thin integration module for what the product does not do out of the box:
  - SMS OTP activation;
  - the event bridge to the rest of the platform;
  - reactions to platform decisions;
  - access-log retention.
- It is an **Open Host Service** to every context: they all conform to its tokens and roles (Context Map #16).

**In scope (user stories).**

| ID | Story | Actor | Priority | SRS |
|---|---|---|---|---|
| [US-002](../../02_User_Stories/Identity%20%26%20Access/US-002%20Job%20Seeker%20Account%20Activation%20by%20Mobile.md) | Job Seeker Account Activation by Mobile | Job Seeker | Must | FR-02 |
| [US-016](../../02_User_Stories/Identity%20%26%20Access/US-016%20Employer%20Account%20Activation%20by%20OTP.md) | Employer Account Activation by OTP | Employer | Must | FR-14 |
| [US-055](../../02_User_Stories/Identity%20%26%20Access/US-055%20Sign%20In%20with%20Username%20and%20Password.md) | Sign In with Username and Password | Job Seeker | Must | FR-49 |
| [US-056](../../02_User_Stories/Identity%20%26%20Access/US-056%20Verify%20Email%20Address.md) | Verify Email Address | Job Seeker | Must | FR-49 |
| [US-057](../../02_User_Stories/Identity%20%26%20Access/US-057%20Multi-Factor%20Authentication.md) | Multi-Factor Authentication | Job Seeker | Must | FR-49 |
| [US-058](../../02_User_Stories/Identity%20%26%20Access/US-058%20Configurable%20Strong%20Password%20Policy.md) | Configurable Strong Password Policy | MoL / PEF Administrator | Must | FR-50 |
| [US-059](../../02_User_Stories/Identity%20%26%20Access/US-059%20Role-Based%20Access%20Control.md) | Role-Based Access Control | MoL / PEF Administrator | Must | FR-51 |
| [US-060](../../02_User_Stories/Identity%20%26%20Access/US-060%20Configurable%20Session%20Timeout.md) | Configurable Session Timeout | MoL / PEF Administrator | Must | FR-52 |
| [US-061](../../02_User_Stories/Identity%20%26%20Access/US-061%20Access%20Logs%20for%20Security%20Monitoring.md) | Access Logs for Security Monitoring | MoL / PEF Administrator | Must | FR-53 |
| [US-157](../../02_User_Stories/Identity%20%26%20Access/US-157%20Reset%20Forgotten%20Password%20by%20SMS.md) | Reset Forgotten Password by SMS | Job Seeker | Must | FR-156 |

**Out of scope.**
- *Profile data.* Job Seeker Profile and Employer Account & Company Profile hold it. Identity & Access stores only what is needed to authenticate: username, email, mobile and credentials.
- *Deciding to ban or deactivate an account.* Administration & Moderation and Job Seeker Profile decide; Identity & Access enforces.
- *Partner API credentials.* Partner API Access holds them.
- *Delivering SMS and email.* That is Notification.

## 2. Clean Architecture layers

The layers below are those of the **thin integration module**. The identity provider is Infrastructure behind ports, not a layer of its own.

```mermaid
flowchart TB
  subgraph InterfaceLayer["Interface layer"]
    InterfaceItems["AccountActivationController (REST)<br/>PasswordResetController (REST)<br/>IdentityAdministrationController (REST: policies, roles, access logs, support actions)<br/>InternalOtpDeliveryController (System only)<br/>IdentityProviderEventListener (provider events in)<br/>IdentityEventConsumer (registrations, account decisions)"]
  end
  subgraph ApplicationLayer["Application layer"]
    ApplicationItems["ProvisionPendingAccountHandler<br/>IssueActivationOtpHandler<br/>IssueEmployerActivationOtpHandler<br/>ActivateAccountWithOtpHandler<br/>ActivateEmployerAccountWithOtpHandler<br/>RequestPasswordResetHandler<br/>ResetPasswordWithOtpHandler<br/>ConfigurePasswordAndSessionPolicyHandler<br/>AssignPermissionsToRoleHandler<br/>DisableSignInHandler<br/>ApplyAccountDecisionHandler<br/>BridgeProviderEventHandler (Sign In, Verify Email Address, Enable Multi-Factor Authentication, Expire Session)<br/>RecordAccessAttemptHandler<br/>Query handlers<br/>Ports: IdentityProviderAdminPort, EventPublisher"]
  end
  subgraph DomainLayer["Domain layer"]
    DomainItems["UserAccount<br/>Role<br/>Permission<br/>Session<br/>OtpChallenge<br/>AccessLog<br/>OtpPolicy<br/>Repository interfaces"]
  end
  subgraph InfrastructureLayer["Infrastructure layer"]
    InfrastructureItems["Keycloak (OIDC, MFA, password policy, brute-force lockout, sessions)<br/>Keycloak admin client<br/>Keycloak event-listener extension<br/>Custom SMS OTP authenticator extension<br/>PostgreSQL (OTP challenges, access log, account links)<br/>Outbox and inbox"]
  end
  InterfaceLayer -->|calls use cases| ApplicationLayer
  ApplicationLayer -->|loads and saves aggregates, raises events| DomainLayer
  InfrastructureLayer -.->|implements repository and port interfaces| DomainLayer
  InfrastructureLayer -.->|implements application ports| ApplicationLayer
```

Dependencies point inwards only: the Domain layer depends on nothing; Application depends on Domain; Interface and Infrastructure depend on Application and Domain abstractions, never the reverse.

### Domain layer

The identity provider holds the authoritative user, credential, role and session records. The module's domain model is the platform's view of them, plus the parts it owns outright: OTP challenges and the access log.

| Building block | Name | Notes |
|---|---|---|
| Aggregate root | `UserAccount` | Account ID (the identity provider's user ID), username, email, mobile, party link (job seeker ID or employer ID), status (PendingActivation, Active, Disabled, Deleted), flags (email verified, MFA enabled), required actions. Lives in the identity provider; the module mirrors the party link and the status. |
| Aggregate | `Role`, `Permission` | `JobSeeker`, `Employer`, `Administrator`, `VerificationOfficer`, `GovernmentOfficial`, `Partner`, `System` (README 3.4), each with fine-grained permissions (FR-51, FR-142). Held as identity provider roles and client scopes. |
| Aggregate | `Session` | Held by the identity provider: idle and maximum lifetimes from the policy (FR-52). |
| Aggregate | `OtpChallenge` | Owned by the module: purpose (Activation, EmployerActivation, PasswordReset), user account, code hash, expiry, attempts, status. The plain code exists only until Notification has fetched it for delivery. |
| Aggregate | `AccessLog` | Owned by the module: an append-only list of authentication and authorization events (FR-53, NFR-25). |
| Value objects | `PasswordPolicy` (length, complexity, history, expiry; FR-50, NFR-23), `SessionPolicy` (idle and maximum timeout; FR-52), `OtpCode`, `OtpPurpose`, `AccessOutcome` | |
| Domain service | `OtpPolicy` | 6 digits, 5-minute expiry, at most 5 attempts, at most 3 resends per hour. **Assumption**, configurable. |
| Domain events | EV-004, EV-005, EV-014, EV-017, EV-018, EV-019, EV-041, EV-042, EV-097 to EV-101, EV-123 | |
| Repository interfaces | `OtpChallengeRepository`, `AccessLogRepository`, `AccountLinkRepository` | The identity provider is reached through `IdentityProviderAdminPort`. |

### Application layer

| Use case (handler) | Kind | Event Storming command | Stories | Emits |
|---|---|---|---|---|
| `ProvisionPendingAccountHandler` | Command (synchronous, from registration; README 2.3) | - | US-002, US-016 | none |
| `IssueActivationOtpHandler` | Command (from PO-01) | Issue Activation OTP | US-002 | EV-014 Activation OTP Issued |
| `IssueEmployerActivationOtpHandler` | Command (from PO-17) | Issue Employer Activation OTP | US-016 | EV-041 Employer Activation OTP Issued |
| `ActivateAccountWithOtpHandler` | Command | Activate Account With OTP | US-002 | EV-017 Job Seeker Account Activated |
| `ActivateEmployerAccountWithOtpHandler` | Command | Activate Employer Account With OTP | US-016 | EV-042 Employer Account Activated |
| `BridgeProviderEventHandler` (sign-in) | Provider event → domain event | Sign In | US-055 | EV-097 User Signed In |
| `BridgeProviderEventHandler` (email) | Provider event → domain event | Verify Email Address | US-056 | EV-018 Email Address Verified |
| `BridgeProviderEventHandler` (MFA) | Provider event → domain event | Enable Multi-Factor Authentication | US-057 | EV-019 Multi-Factor Authentication Enabled |
| `BridgeProviderEventHandler` (session) | Provider event or idle check → domain event | Expire Session | US-060 | EV-098 Session Timed Out |
| `RequestPasswordResetHandler` | Command | Request Password Reset | US-157 | EV-100 Password Reset Requested |
| `ResetPasswordWithOtpHandler` | Command | Reset Password With OTP | US-157, US-058 | EV-101 Password Reset |
| `ConfigurePasswordAndSessionPolicyHandler` | Command | Configure Password and Session Policy | US-058, US-060 | EV-004 Authentication Policy Configured |
| `AssignPermissionsToRoleHandler` | Command | Assign Permissions to Role | US-059 | EV-005 Role Permissions Assigned |
| `RecordAccessAttemptHandler` | Command (from PO-51; also for failed sign-ins and lockouts) | Record Access Attempt | US-061 | EV-099 Access Attempt Logged |
| `DisableSignInHandler` | Command (from PO-45) | Disable Sign-In | US-059 (enforcement of RBAC and account state) | EV-123 User Account Disabled |
| `ApplyAccountDecisionHandler` | Event reaction (EV-115 approve, EV-118 force credential reset) | - | US-058 | none |
| `GetAccessLogQueryHandler`, `ListAccountsQueryHandler`, `GetOtpForDeliveryQueryHandler` | Queries | - | US-061 | - |

**Ports (driven).**

| Port | Purpose | Adapter |
|---|---|---|
| `IdentityProviderAdminPort` | Create, enable or disable a user; set required actions; read and write the realm password and session policy; manage roles; list users | Keycloak admin REST client |
| `EventPublisher` | Integration events | Outbox |

### Infrastructure layer

**Keycloak** (README section 5) with a dedicated realm for the platform:

- OIDC authorization code flow with PKCE for the web front end;
- TOTP MFA, which is required for `Administrator` and `VerificationOfficer` (NFR-22) and optional for everyone else (FR-49);
- password policy (FR-50, NFR-23);
- brute-force detection and lockout (NFR-26);
- SSO idle and maximum session lifetimes (FR-52);
- an OpenID Connect identity-brokering option for future third-party sign-in (NFR-28).

**Two small Keycloak extensions:**

- an **SMS OTP authenticator** for activation and reset;
- an **event listener** that forwards Keycloak's login, login-error, logout, update-password, verify-email and update-TOTP events to the module.

**Module store.** PostgreSQL schema `identity_access` for OTP challenges, the access log (partitioned monthly) and the account-to-party links. Keycloak keeps its own database. No other context reads either.

### Interface layer

- Keycloak's standard OIDC endpoints and account console, for sign-in, email verification and MFA.
- The module's REST endpoints under `/api/v1/identity` (section 5).
- Event consumers.

## 3. Domain model

**Aggregates and invariants.**

- **`UserAccount`**
  - A pending account cannot sign in. It becomes Active only through a valid activation OTP (FR-02, FR-14), or through an administrator path (HS-27).
  - A Disabled or Deleted account cannot sign in, and its sessions are revoked at once (PO-45).
- **`OtpChallenge`**
  - Single use. Valid only before its expiry and within its attempt limit.
  - The plain code is readable once by Notification, then wiped. Only its hash remains.
- **Passwords and sessions**
  - A password must satisfy the policy in force at the time it is set.
  - A changed policy applies at the next password change. Forced rotation follows the expiry setting.
- **`AccessLog`**
  - Every sign-in, failed sign-in, lockout, timeout, password reset and privilege change is logged (FR-53, NFR-25).
  - The log is append-only.

```mermaid
classDiagram
  class UserAccount {
    <<AggregateRoot>>
    +UserAccountId id
    +String username
    +EmailAddress email
    +MobileNumber mobile
    +PartyReference party
    +AccountStatus status
    +bool emailVerified
    +bool mfaEnabled
    +activate()
    +disable(String reason)
    +requireCredentialReset()
  }
  class Role {
    <<AggregateRoot>>
    +String name
    +Set~Permission~ permissions
    +assign(Set~Permission~ permissions)
  }
  class Permission {
    <<ValueObject>>
    +String code
  }
  class Session {
    <<Entity>>
    +SessionId id
    +UserAccountId userAccountId
    +Instant startedAt
    +Instant lastSeenAt
    +SessionPolicy policy
  }
  class OtpChallenge {
    <<AggregateRoot>>
    +OtpChallengeId id
    +UserAccountId userAccountId
    +OtpPurpose purpose
    +String codeHash
    +Instant expiresAt
    +int attempts
    +ChallengeStatus status
    +verify(OtpCode code) bool
    +releaseForDelivery() OtpCode
  }
  class AccessLog {
    <<AggregateRoot>>
    +append(AccessLogEntry entry)
  }
  class AccessLogEntry {
    <<ValueObject>>
    +UserAccountId userAccountId
    +String eventType
    +AccessOutcome outcome
    +String sourceIp
    +Instant occurredAt
  }
  class PasswordPolicy {
    <<ValueObject>>
    +int minimumLength
    +bool requireMixedCase
    +bool requireDigit
    +bool requireSymbol
    +int historyCount
    +int expiryDays
  }
  UserAccount "1" --> "1..*" Role
  Role *-- "0..*" Permission
  UserAccount "1" --> "0..*" Session
  OtpChallenge --> UserAccount
  AccessLog *-- "0..*" AccessLogEntry
```

## 4. Commands, events and policies

**Commands and the events they produce (owned events).**

| ID | Domain event | Command | Actor / trigger | Aggregate | Integration event? Consumers | SRS | Pivotal |
|---|---|---|---|---|---|---|---|
| EV-004 | Authentication Policy Configured | Configure Password and Session Policy | MoL/PEF Administrator | UserAccount policy (password rules, session timeout) | N | FR-50, FR-52 | N |
| EV-005 | Role Permissions Assigned | Assign Permissions to Role | MoL/PEF Administrator | Role / Permission | N | FR-51, FR-142 | N |
| EV-014 | Activation OTP Issued | Issue Activation OTP | Policy PO-01 | OtpChallenge | Y: Notification | FR-02, FR-156 | N |
| EV-017 | Job Seeker Account Activated | Activate Account With OTP | Job Seeker | UserAccount | Y: Job Seeker Profile, Content & Help Center | FR-02 | Y |
| EV-018 | Email Address Verified | Verify Email Address | Any signed-in user | UserAccount | N | FR-49 | N |
| EV-019 | Multi-Factor Authentication Enabled | Enable Multi-Factor Authentication | Any signed-in user | UserAccount | N | FR-49 | N |
| EV-041 | Employer Activation OTP Issued | Issue Employer Activation OTP | Policy PO-17 | OtpChallenge | Y: Notification | FR-14, FR-156 | N |
| EV-042 | Employer Account Activated | Activate Employer Account With OTP | Employer | UserAccount | Y: Employer Account & Company Profile, Employer Verification, Content & Help Center | FR-14 | Y |
| EV-097 | User Signed In | Sign In | Any signed-in user | Session | Y: Recommendation, Activity Tracking | FR-49, FR-52, FR-63 | N |
| EV-098 | Session Timed Out | Expire Session | Time (scheduler) | Session | N | FR-52 | N |
| EV-099 | Access Attempt Logged | Record Access Attempt | Policy PO-51 | AccessLog | N | FR-53 | N |
| EV-100 | Password Reset Requested | Request Password Reset | Any signed-in user | OtpChallenge | Y: Notification | FR-156, FR-49 | N |
| EV-101 | Password Reset | Reset Password With OTP | Any signed-in user | UserAccount | N | FR-156, FR-50 | N |
| EV-123 | User Account Disabled | Disable Sign-In | Policy PO-45 | UserAccount | N | FR-39, FR-10, FR-51 | N |

Basis noted in the Event Storming for these events:

- EV-004 Authentication Policy Configured: SRS. Assumption: password and session parameters are held in Identity & Access, not in System Settings.

**Events consumed from other contexts.**

| ID | Event consumed | Published by | Reaction in this context |
|---|---|---|---|
| EV-013 | Job Seeker Registered | Job Seeker Profile | PO-01: Whenever a job seeker registers, then create the user account and issue an activation OTP. |
| EV-040 | Employer Registered | Employer Account & Company Profile | PO-17: Whenever an employer registers, then create the account and issue an activation OTP. |
| EV-115 | User Account Approved | Administration & Moderation | `ApplyAccountDecisionHandler` enables an account that was awaiting administrator approval. |
| EV-116 | User Account Banned | Administration & Moderation | PO-45: Whenever an account is banned or deactivated (by an administrator or by the job seeker), then disable sign-in for it. |
| EV-117 | User Account Deactivated by Administrator | Administration & Moderation | PO-45: Whenever an account is banned or deactivated (by an administrator or by the job seeker), then disable sign-in for it. |
| EV-118 | Account Credentials Reset by Administrator | Administration & Moderation | `ApplyAccountDecisionHandler` revokes the sessions and sets the required action "update password" (or "configure MFA"), so the user must set new credentials at next sign-in. Notification tells the user (PO-16). |
| EV-143 | Account Deactivation Requested | Job Seeker Profile | PO-45: Whenever an account is banned or deactivated (by an administrator or by the job seeker), then disable sign-in for it. |
| EV-144 | Account Deletion Requested | Job Seeker Profile | PO-45: Whenever an account is banned or deactivated (by an administrator or by the job seeker), then disable sign-in for it. |

**Policies owned by this context.**

| ID | Policy | Triggered by | Command issued | Resulting events | Basis |
|---|---|---|---|---|---|
| PO-01 | Whenever a job seeker registers, then create the user account and issue an activation OTP. | EV-013 Job Seeker Registered | Issue Activation OTP | EV-014 Activation OTP Issued | SRS |
| PO-17 | Whenever an employer registers, then create the account and issue an activation OTP. | EV-040 Employer Registered | Issue Employer Activation OTP | EV-041 Employer Activation OTP Issued | SRS |
| PO-45 | Whenever an account is banned or deactivated (by an administrator or by the job seeker), then disable sign-in for it. | EV-116 User Account Banned; EV-117 User Account Deactivated by Administrator; EV-143 Account Deactivation Requested; EV-144 Account Deletion Requested | Disable Sign-In | EV-123 User Account Disabled | Assumption: a deactivation request takes effect without approval (hotspot). |
| PO-51 | Whenever an access attempt happens (sign-in, failed sign-in, timeout), then write it to the access log. | EV-097 User Signed In; EV-098 Session Timed Out; EV-101 Password Reset | Record Access Attempt | EV-099 Access Attempt Logged | SRS |

**End-to-end flows this context takes part in.**

- **FL-01 Job seeker onboarding to first match**: steps 2 (Activation OTP Issued), 4 (Job Seeker Account Activated).
- **FL-02 Employer registration and verification**: steps 2 (Employer Activation OTP Issued), 4 (Employer Account Activated).
- **FL-07 Job search with saved-search alert**: steps 1 (User Signed In).
- **FL-10 Password reset**: steps 1 (Password Reset Requested), 4 (Password Reset), 5 (Access Attempt Logged).
- **FL-11 Job seeker leaves the platform**: steps 3 (User Account Disabled).

## 5. API design

**Standard identity provider endpoints** (adopted, not designed here):

- OIDC discovery, authorize, token, user-info and logout (US-055);
- account console for email verification and TOTP setup (US-056, US-057).

**Thin module REST endpoints.** Base path `/api/v1/identity`. Each endpoint below is a separate list item.

- **`POST /accounts`**
  - Request: `{ username, email, mobile, password, partyType, partyId, preferredLanguage }`.
  - Response: `201 { userAccountId, status: PendingActivation }`, or `409` for a duplicate, or `422` if the password breaks the policy.
  - Role: `System` (Job Seeker Profile, Employer Account & Company Profile).
  - Stories: US-002, US-016.
- **`POST /activations`**
  - Request: `{ userAccountId, code }`.
  - Response: `200 { status: Active }`, or `400` for a wrong or expired code, or `429` after too many attempts.
  - Role: `Guest`.
  - Stories: US-002, US-016.
- **`POST /activations/{userAccountId}/resend`**
  - Response: `202`, or `429`.
  - Role: `Guest` (rate-limited).
  - Stories: US-002, US-016.
- **`POST /password-resets`**
  - Request: `{ mobile or email }`.
  - Response: `202` (always the same response, so the endpoint does not reveal which accounts exist).
  - Role: `Guest`.
  - Story: US-157.
- **`POST /password-resets/confirm`**
  - Request: `{ otpChallengeId, code, newPassword }`.
  - Response: `200`, or `400` / `422`.
  - Role: `Guest`.
  - Stories: US-157, US-058.
- **`GET /policies`**
  - Response: `{ password: PasswordPolicy, session: SessionPolicy, otp: OtpPolicy }`.
  - Role: `Administrator`.
  - Stories: US-058, US-060.
- **`PUT /policies/password`**
  - Request: a `PasswordPolicy`.
  - Response: `200`.
  - Role: `Administrator` (MFA required).
  - Story: US-058.
- **`PUT /policies/session`**
  - Request: `{ idleTimeoutMinutes, maximumSessionHours }`.
  - Response: `200`.
  - Role: `Administrator`.
  - Story: US-060.
- **`GET /roles`**
  - Response: the role and permission matrix.
  - Role: `Administrator`.
  - Story: US-059.
- **`PUT /roles/{role}/permissions`**
  - Request: `{ permissions[] }`.
  - Response: `200`.
  - Role: `Administrator`.
  - Story: US-059.
- **`GET /access-logs`**
  - Request: `userAccountId`, `eventType`, `outcome`, `from`, `to`, `cursor`.
  - Response: the entries, exportable.
  - Role: `Administrator` with the auditor permission.
  - Story: US-061.
- **`GET /accounts`**
  - Request: `status`, `role`, `q`.
  - Response: masked account list.
  - Role: `Administrator`; `System` (Administration & Moderation).
  - Story: US-059.
- **`POST /accounts/{userAccountId}/unlock`** and **`POST /accounts/{userAccountId}/resend-activation`**
  - Response: `200`.
  - Role: `Administrator` (support, FR-40).
  - Story: US-061.
- **`GET /internal/otp-challenges/{otpChallengeId}/delivery-code`**
  - Response: `{ code, mobile, locale }` once, then `410 Gone`.
  - Role: `System` (Notification only).
  - Stories: US-002, US-157.

**Integration events published.**

| Event | Message type | Consumers | Payload (`data`) fields |
|---|---|---|---|
| EV-014 Activation OTP Issued | `identity-access.ActivationOTPIssued.v1` | Notification | `otpChallengeId`, `userAccountId`, `purpose` (Activation), `expiresAt`, `locale` (the code itself is fetched once through the internal delivery endpoint) |
| EV-017 Job Seeker Account Activated | `identity-access.JobSeekerAccountActivated.v1` | Job Seeker Profile, Content & Help Center | `userAccountId`, `jobSeekerId`, `activatedAt` |
| EV-041 Employer Activation OTP Issued | `identity-access.EmployerActivationOTPIssued.v1` | Notification | `otpChallengeId`, `userAccountId`, `purpose` (EmployerActivation), `expiresAt`, `locale` |
| EV-042 Employer Account Activated | `identity-access.EmployerAccountActivated.v1` | Employer Account & Company Profile, Employer Verification, Content & Help Center | `userAccountId`, `employerId`, `activatedAt` |
| EV-097 User Signed In | `identity-access.UserSignedIn.v1` | Recommendation, Activity Tracking | `userAccountId`, `role`, `partyType`, `partyId`, `mfaUsed`, `signedInAt` |
| EV-100 Password Reset Requested | `identity-access.PasswordResetRequested.v1` | Notification | `otpChallengeId`, `userAccountId`, `purpose` (PasswordReset), `expiresAt`, `locale` |

**Integration events consumed.**

| Event | Message type | Publisher | Payload fields (defined in the publisher design) |
|---|---|---|---|
| EV-013 Job Seeker Registered | `job-seeker-profile.JobSeekerRegistered.v1` | Job Seeker Profile | `jobSeekerId`, `userAccountId`, `preferredLanguage`, `registrationChannel` (Self / Administrator), `registeredAt` |
| EV-040 Employer Registered | `employer-account.EmployerRegistered.v1` | Employer Account & Company Profile | `employerId`, `userAccountId`, `hasRegistrationNumber`, `preferredLanguage`, `registrationChannel` (Self / Administrator), `registeredAt` |
| EV-115 User Account Approved | `administration.UserAccountApproved.v1` | Administration & Moderation | `userAccountId`, `adminActionId`, `approvedBy`, `approvedAt` |
| EV-116 User Account Banned | `administration.UserAccountBanned.v1` | Administration & Moderation | `userAccountId`, `moderationDecisionId`, `reasonCode`, `bannedBy`, `bannedAt` |
| EV-117 User Account Deactivated by Administrator | `administration.UserAccountDeactivatedByAdministrator.v1` | Administration & Moderation | `userAccountId`, `adminActionId`, `reasonCode`, `deactivatedBy`, `deactivatedAt` |
| EV-118 Account Credentials Reset by Administrator | `administration.AccountCredentialsResetByAdministrator.v1` | Administration & Moderation | `userAccountId`, `adminActionId`, `resetKind` (Password / MultiFactor), `requestedBy`, `requestedAt` |
| EV-143 Account Deactivation Requested | `job-seeker-profile.AccountDeactivationRequested.v1` | Job Seeker Profile | `jobSeekerId`, `userAccountId`, `requestedAt` |
| EV-144 Account Deletion Requested | `job-seeker-profile.AccountDeletionRequested.v1` | Job Seeker Profile | `jobSeekerId`, `userAccountId`, `requestedAt`, `erasureDueAt` |

## 6. Data model

**Keycloak database (adopted).** Users, credentials, roles, client scopes, sessions and realm policy. It is owned by this context and managed only through Keycloak.

**Module schema `identity_access`:**

| Table | Key fields | Notes |
|---|---|---|
| `account_link` | `user_account_id` (PK), `party_type` (JobSeeker / Employer / Administrator), `party_id`, `status` | Mirrors the status for fast checks and events. |
| `otp_challenge` | `id`, `user_account_id`, `purpose`, `code_hash`, `delivery_code` (encrypted; wiped after fetch), `expires_at`, `attempts`, `resend_count`, `status` | |
| `access_log_entry` | `id`, `user_account_id?`, `username_hash?`, `event_type`, `outcome`, `source_ip`, `user_agent`, `occurred_at` | Monthly partitions. **Assumption**: retention 12 months (NFR-135). |
| `outbox_message`, `inbox_message` | standard | |

## 7. Integration

| This context is | Counterpart | Pattern | Source | What flows | Implementation |
|---|---|---|---|---|---|
| Downstream (consumer) | Administration & Moderation | Domain events | Proposed in Event Storming section 6 | Events: EV-115 User Account Approved, EV-116 User Account Banned, EV-117 User Account Deactivated by Administrator, EV-118 Account Credentials Reset by Administrator | Proposed flow. EV-116 and EV-117 trigger PO-45 (disable sign-in, revoke sessions). EV-115 enables an account awaiting approval. EV-118 forces a credential reset. Administration & Moderation decides; this context enforces. |
| Downstream (consumer) | Employer Account & Company Profile | Domain events | Proposed in Event Storming section 6 | Events: EV-040 Employer Registered | Proposed flow. EV-040 triggers PO-17, which issues the employer activation OTP. |
| Downstream (consumer) | Job Seeker Profile | Domain events | Proposed in Event Storming section 6 | Events: EV-013 Job Seeker Registered, EV-143 Account Deactivation Requested, EV-144 Account Deletion Requested | Proposed flow. EV-013 triggers PO-01, which issues the activation OTP (the account itself was provisioned synchronously). EV-143 and EV-144 trigger PO-45, which disables sign-in. Deletion also schedules the identity record's erasure when the profile's grace period ends. |
| Upstream (supplier) | All contexts | Open Host Service / Conformist | Context Map #16 | Authenticated user, roles and permissions | **Open Host Service** (Context Map #16). OIDC tokens (JWT) carry the user account ID, the role(s), the party ID (job seeker or employer) and the permission claims. Every module validates tokens locally against the provider's published keys, so Identity & Access is not on the request path for ordinary calls. The other contexts are **conformists** to these roles and claims. |
| Upstream (supplier) | Notification | Domain events -> Open Host Service | Context Map #21 | Events: EV-014 Activation OTP Issued, EV-041 Employer Activation OTP Issued, EV-100 Password Reset Requested | EV-014, EV-041 and EV-100 trigger PO-02, which sends the OTP by SMS. Notification fetches the code once through the internal delivery endpoint; the code never travels on the bus. |
| Upstream (supplier) | Job Seeker Profile | Domain events | Event Storming consumer column (cross-cutting fan-in) | Events: EV-017 Job Seeker Account Activated | EV-017 Job Seeker Account Activated activates the profile and starts the profile completion prompt (PO-52). |
| Upstream (supplier) | Content & Help Center | Domain events | Event Storming consumer column (cross-cutting fan-in) | Events: EV-017 Job Seeker Account Activated, EV-042 Employer Account Activated | EV-017 and EV-042 trigger the guided tour for new users (PO-04). |
| Upstream (supplier) | Employer Account & Company Profile | Domain events | Event Storming consumer column (cross-cutting fan-in) | Events: EV-042 Employer Account Activated | EV-042 Employer Account Activated activates the employer. |
| Upstream (supplier) | Employer Verification | Domain events | Event Storming consumer column (cross-cutting fan-in) | Events: EV-042 Employer Account Activated | EV-042 triggers automatic verification (PO-18). |
| Upstream (supplier) | Recommendation | Domain events | Event Storming consumer column (cross-cutting fan-in) | Events: EV-097 User Signed In | EV-097 User Signed In refreshes the recommended jobs shown on login (PO-13, FR-63). |
| Upstream (supplier) | Activity Tracking | Domain events | Event Storming consumer column (cross-cutting fan-in) | Events: EV-097 User Signed In | EV-097 is recorded as activity and opens a live session (FR-119). |

## 8. Non-functional concerns

| Concern | SRS | How this context meets it |
|---|---|---|
| Authentication strength | NFR-22, NFR-23, NFR-26, NFR-28 | MFA mandatory for administrators and optional for all. Policy-driven passwords. Lockout after N failures. OIDC for future federation. |
| Sessions | NFR-27, FR-52 | Short-lived access tokens, rotating refresh tokens, idle and maximum timeouts from the policy. Sessions are revoked on disable. |
| Access logging | NFR-25, NFR-43, FR-53 | Every provider event is bridged into the access log. Suspicious patterns raise alerts through System Performance Monitoring (NFR-44). |
| Rate limiting | NFR-48 | OTP send, verify and reset endpoints are rate-limited per account and per IP, at the gateway and in `OtpPolicy`. |
| Availability | NFR-50, NFR-54 | The identity provider is clustered (two or more nodes) on the shared database cluster. Local token validation means other modules keep working briefly during an identity outage. |
| Privacy | NFR-29, NFR-39 | Only the authentication attributes are stored. OTP codes are hashed. Access logs hash unknown usernames. |
| Arabic and English | NFR-85, NFR-86 | Login, reset and OTP screens are themed and localised in both languages, with RTL. SMS texts come from Notification's bilingual templates. |
| Accessibility | NFR-78 | Accessible login theme. OTP entry works with screen readers and supports paste. |

## 9. Build, buy or adopt

**Adopt Keycloak** (open source, self-hostable, OIDC-certified).

It covers out of the box:

- sign-in (FR-49), email verification (FR-49), TOTP MFA (FR-49, NFR-22);
- password policy (FR-50), RBAC (FR-51), sessions and timeouts (FR-52);
- lockout (NFR-26), OAuth 2.0 and OIDC (NFR-28);
- event hooks for access logs (FR-53).

Alternatives: any OIDC-certified identity provider, including a managed cloud service once hosting is decided (SRS Appendix B (2)).

**Keep in-house, as a thin module:**

1. SMS OTP activation and reset: a Keycloak authenticator extension plus the `OtpChallenge` store.
2. The event bridge: provider events → EV-097, EV-018, EV-019, EV-098, EV-099, EV-101.
3. Consumers that enforce platform decisions: PO-45, EV-115, EV-118.
4. Access-log retention and querying.

**Do not build:** password hashing, token issuing, MFA or session management.

## 10. Open questions

**Event Storming hotspots affecting this context.**

| ID | Hotspot | SRS | Why it matters |
|---|---|---|---|
| HS-05 | Which channel activates a job seeker: mobile OTP (FR-02), email or mobile (FR-03), or email verification (FR-49)? Are both required? | FR-02, FR-03, FR-49 | Defines the pivotal 'Account Activated' event and when onboarding Level 2 unlocks. |
| HS-23 | What are the semantics of ban, deactivate and suspend (FR-39, FR-45)? Are they reversible, and what does the user see? | FR-39, FR-45 | Three admin actions with unclear differences; each needs its own event and recovery path. |
| HS-24 | FR-119 'MOL Life dashboard' (read: live) links current logins to user profiles. Which roles may see who is online? | FR-119, FR-51 | Live session data plus profile links is personal data; access must follow role-based control (FR-51). |
| HS-27 | When an administrator adds a job seeker or employer (FR-38), how is the account activated and how is consent captured? | FR-38, FR-02, FR-14 | Admin-created accounts bypass self-registration and the OTP activation events. |

**New questions from this design.**

1. **Usernames.** Is the username the email, the mobile number, or a separate handle? FR-49 says "username/password".
2. **MFA factors.** Which MFA factors are acceptable for job seekers: TOTP apps only, or SMS too? SMS costs money and is weaker.
3. **Session timeouts.** What session timeouts should apply? The design assumes an idle timeout of 30 minutes, with a longer timeout for job seekers on mobile.
4. **Retention.** How long must access logs be kept (NFR-135)?
