# Technical Design: Notification

| Field | Value |
|---|---|
| Bounded Context | Notification |
| Domain | Notification (Generic) |
| SRS | section 3.6.1, 3.6.2, 3.6.3; FR-143 to FR-150, FR-152 to FR-160 |
| Key aggregates / entities (Context Map) | Notification, NotificationTemplate, NotificationPreference, DeliveryLog, Channel (email, in-app, SMS) |
| User stories | 14 (14 Must = SRS SHALL, Phase 1; 0 Should = SRS SHOULD, Phase 2) |
| Domain events owned | 10 (0 integration events) |
| Events consumed from other contexts | 16 |
| Module / message prefix | `notification` |

_Sources: Annex A SRS (Sections 3 to 6), `01_Context_Map/Bounded Contexts.md`, `03_Event_Storming/Event Storming.xlsx`, `02_User_Stories/Notification/`. Conventions shared by every context are in [the Technical Design README](../README.md). Anything not stated in those sources is marked **Assumption**._

## 1. Purpose and scope

**Responsibility.** Notification delivers messages to people on three channels.

- **Email.** Notifications for important events (FR-143), customisable templates with dynamic content (FR-144), user preferences (FR-145), immediate or digest delivery (FR-146), a log of every email (FR-147) and anti-spam compliance (FR-148).
- **In-app.** A notification centre (FR-149) with real-time display (FR-150), history (FR-152), preferences (FR-153), type indicators (FR-154), and read, delete and act on each notification (FR-155).
- **SMS.** Registration codes, password reset and critical updates (FR-156), opt-in (FR-157), essential messages only (FR-158), delivery tracking and logging (FR-159), and telecom compliance (FR-160).

**Domain and type.** It belongs to the Notification domain, which is **Generic**.

- Adopt a notification service and keep a thin module that turns domain events into notifications.
- Notification is a **conformist, fan-in** context: it consumes 16 events from 9 contexts and publishes no integration events (Event Storming section 6).
- The domain contexts decide *what happened*. Notification decides only *who*, *which channel*, *when* and *in which language*.

**In scope (user stories).**

| ID | Story | Actor | Priority | SRS |
|---|---|---|---|---|
| [US-146](../../02_User_Stories/Notification/US-146%20Email%20Notifications%20for%20Important%20Events.md) | Email Notifications for Important Events | Job Seeker | Must | FR-143 |
| [US-147](../../02_User_Stories/Notification/US-147%20Customisable%20Email%20Templates.md) | Customisable Email Templates | MoL / PEF Administrator | Must | FR-144 |
| [US-148](../../02_User_Stories/Notification/US-148%20Email%20Notification%20Preferences%20and%20Digest.md) | Email Notification Preferences and Digest | Job Seeker | Must | FR-145, FR-146 |
| [US-149](../../02_User_Stories/Notification/US-149%20Email%20Notification%20Log.md) | Email Notification Log | MoL / PEF Administrator | Must | FR-147 |
| [US-150](../../02_User_Stories/Notification/US-150%20Anti-Spam%20Compliant%20Email.md) | Anti-Spam Compliant Email | Job Seeker | Must | FR-148 |
| [US-151](../../02_User_Stories/Notification/US-151%20In-App%20Notification%20Centre%20and%20History.md) | In-App Notification Centre and History | Job Seeker | Must | FR-149, FR-152 |
| [US-152](../../02_User_Stories/Notification/US-152%20Real-Time%20Notifications%20with%20Type%20Indicators.md) | Real-Time Notifications with Type Indicators | Job Seeker | Must | FR-150, FR-154 |
| [US-154](../../02_User_Stories/Notification/US-154%20In-App%20Notification%20Preferences.md) | In-App Notification Preferences | Job Seeker | Must | FR-153 |
| [US-155](../../02_User_Stories/Notification/US-155%20Mark%2C%20Delete%20and%20Act%20on%20Notifications.md) | Mark, Delete and Act on Notifications | Job Seeker | Must | FR-155 |
| [US-156](../../02_User_Stories/Notification/US-156%20SMS%20for%20Registration%20Codes%20and%20Critical%20Updates.md) | SMS for Registration Codes and Critical Updates | Job Seeker | Must | FR-156 |
| [US-158](../../02_User_Stories/Notification/US-158%20Opt%20In%20to%20SMS%20Notifications.md) | Opt In to SMS Notifications | Job Seeker | Must | FR-157 |
| [US-159](../../02_User_Stories/Notification/US-159%20Limit%20SMS%20to%20Essential%20Communications.md) | Limit SMS to Essential Communications | System | Must | FR-158 |
| [US-160](../../02_User_Stories/Notification/US-160%20Track%20and%20Log%20SMS%20Delivery.md) | Track and Log SMS Delivery | MoL / PEF Administrator | Must | FR-159 |
| [US-161](../../02_User_Stories/Notification/US-161%20Telecom-Compliant%20SMS%20Messaging.md) | Telecom-Compliant SMS Messaging | System | Must | FR-160 |

**Out of scope.**
- *The business content and the decision that something is worth telling.* That comes from the publishing contexts' events.
- *Weekly recommendation content.* Recommendation compiles it (EV-092); Notification delivers it (HS-25).
- *News articles on dashboards (FR-165).* That is Content & Help Center.

## 2. Clean Architecture layers

```mermaid
flowchart TB
  subgraph InterfaceLayer["Interface layer"]
    InterfaceItems["NotificationEventConsumer (16 event types)<br/>NotificationCentreController (REST and WebSocket proxy)<br/>PreferenceController (REST)<br/>TemplateAdministrationController (REST)<br/>DeliveryLogController (REST)<br/>SmsDeliveryReceiptWebhook<br/>UnsubscribeController"]
  end
  subgraph ApplicationLayer["Application layer"]
    ApplicationItems["SendSmsHandler<br/>RecordSmsDeliveryStatusHandler<br/>SendEmailNotificationHandler<br/>SendEmailDigestHandler<br/>DeliverInAppNotificationHandler<br/>NotifyUserHandler (PO-16 router)<br/>MarkNotificationAsReadHandler<br/>DeleteNotificationHandler<br/>UpdateNotificationPreferencesHandler<br/>OptInToSmsNotificationsHandler<br/>EditNotificationTemplateHandler<br/>Query handlers<br/>Ports: NotificationServicePort, RecipientDirectoryPort, OtpDeliveryPort"]
  end
  subgraph DomainLayer["Domain layer"]
    DomainItems["Notification<br/>NotificationTemplate<br/>NotificationPreference<br/>DeliveryLog<br/>Channel<br/>NotificationTrigger catalogue<br/>EssentialSmsPolicy<br/>Repository interfaces"]
  end
  subgraph InfrastructureLayer["Infrastructure layer"]
    InfrastructureItems["Novu (workflows, digests, in-app inbox, subscriber preferences, provider integrations)<br/>SMTP email provider<br/>Licensed SMS gateway aggregator<br/>Job Seeker Profile, Employer Account and Identity & Access clients<br/>PostgreSQL (triggers, opt-ins, delivery log mirror)<br/>Inbox"]
  end
  InterfaceLayer -->|calls use cases| ApplicationLayer
  ApplicationLayer -->|loads and saves aggregates, raises events| DomainLayer
  InfrastructureLayer -.->|implements repository and port interfaces| DomainLayer
  InfrastructureLayer -.->|implements application ports| ApplicationLayer
```

Dependencies point inwards only: the Domain layer depends on nothing; Application depends on Domain; Interface and Infrastructure depend on Application and Domain abstractions, never the reverse.

### Domain layer

| Building block | Name | Notes |
|---|---|---|
| Aggregate | `Notification` | One message to one recipient on one channel: type, template key, locale, data, status (Queued, Sent, Delivered, Failed, Read, Deleted), whether it was sent immediately or in a digest, and the action link. |
| Aggregate | `NotificationTemplate` | Per notification type and channel: Arabic and English bodies with dynamic fields (FR-144), and a subject for email. Versioned. |
| Aggregate | `NotificationPreference` | Per user: email and in-app on or off per category, immediate or digest (FR-145, FR-146, FR-153), SMS opt-in with the mobile number (FR-157). |
| Aggregate | `DeliveryLog` | An append-only record per email and SMS: provider message ID, status changes, times (FR-147, FR-159). |
| Value object | `Channel` | Email, InApp, Sms. |
| Value objects | `NotificationType` (with a visual indicator, FR-154), `Locale`, `DigestWindow` | |
| Domain service | `NotificationTrigger` catalogue | Maps each consumed event type to the recipient rule, default channels and urgency. See the table below. |
| Domain service | `EssentialSmsPolicy` | Only OTPs, password reset and listed critical types may use SMS (FR-156, FR-158, HS-26). It also applies telecom rules: quiet hours, sender ID, length (FR-160). |
| Domain events | EV-008, EV-015, EV-016, EV-038, EV-039, EV-108 to EV-112 | |
| Repository interfaces | `NotificationTriggerRepository`, `SmsOptInRepository`, `DeliveryLogRepository` | Notifications, templates and preferences live in the adopted service and are reached through `NotificationServicePort`. |

**Notification trigger catalogue.** Defaults; **Assumption** where the SRS is silent (HS-25, HS-26).

| Event | Recipient | Default channels | SMS allowed |
|---|---|---|---|
| EV-014 Activation OTP Issued, EV-041 Employer Activation OTP Issued | The registering user | SMS | Yes (FR-156) |
| EV-100 Password Reset Requested | The user | SMS | Yes (FR-156) |
| EV-118 Account Credentials Reset by Administrator | The user | Email, SMS | Yes (security-critical) |
| EV-031 Profile Completion Prompted | Job seeker | In-app, email (digest) | No |
| EV-091 Job Recommendations Generated | Job seeker | In-app | No |
| EV-092 Weekly Job Recommendations Compiled | Job seeker | Email and in-app (HS-25) | No |
| EV-105 New Matching Job Found for Saved Search | Job seeker | Per the saved search's frequency: immediate or digest | No |
| EV-090 Candidate Shortlist Generated, EV-093 Candidate Recommendations Generated | Employer | In-app, email (digest) | No |
| EV-049 Automatic Verification Failed | Employer | Email, in-app | No |
| EV-052 Employer Verification Rejected, EV-053 Verified Employer Badge Granted | Employer | Email, in-app | No |
| EV-129 Periodic Labour Market Report Generated, EV-135 Scheduled Report Distributed | Report recipients | Email | No |
| EV-141 Performance Alert Raised | On-duty administrators | In-app, email; SMS only for critical severity | Critical only |

### Application layer

| Use case (handler) | Kind | Event Storming command | Stories | Emits |
|---|---|---|---|---|
| `SendSmsHandler` | Command (from PO-02) | Send SMS | US-156, US-159, US-161 | EV-015 SMS Sent |
| `RecordSmsDeliveryStatusHandler` | Command (gateway delivery receipt, PO-03) | Record SMS Delivery Status | US-160 | EV-016 SMS Delivery Status Recorded |
| `NotifyUserHandler` | Policy router (PO-16): resolves the recipient, preferences and channels | - | US-146, US-152 | via the handlers below |
| `SendEmailNotificationHandler` | Command (from PO-16) | Send Email Notification | US-146, US-149, US-150 | EV-108 Email Notification Sent |
| `SendEmailDigestHandler` | Command (scheduler) | Send Email Digest | US-148 | EV-109 Email Digest Sent |
| `DeliverInAppNotificationHandler` | Command (from PO-16) | Deliver In-App Notification | US-151, US-152 | EV-110 In-App Notification Delivered |
| `MarkNotificationAsReadHandler` | Command | Mark Notification as Read | US-155 | EV-111 Notification Marked as Read |
| `DeleteNotificationHandler` | Command | Delete Notification | US-155 | EV-112 Notification Deleted |
| `UpdateNotificationPreferencesHandler` | Command | Update Notification Preferences | US-148, US-154 | EV-038 Notification Preferences Updated |
| `OptInToSmsNotificationsHandler` | Command | Opt In to SMS Notifications | US-158 | EV-039 SMS Notifications Opted In |
| `EditNotificationTemplateHandler` | Command | Edit Notification Template | US-147 | EV-008 Notification Template Customised |
| `GetNotificationCentreQueryHandler`, `GetDeliveryLogQueryHandler`, `GetPreferencesQueryHandler` | Queries | - | US-151, US-149, US-160, US-148 | - |

**Ports (driven).**

| Port | Purpose | Adapter |
|---|---|---|
| `NotificationServicePort` | Triggers workflows, manages subscribers, preferences and templates, and reads the in-app feed and delivery activity | Novu API |
| `RecipientDirectoryPort` | Turns a `jobSeekerId`, `employerId` or user account ID into a user account, locale, email and mobile | Job Seeker Profile, Employer Account & Company Profile and Identity & Access queries (cached briefly) |
| `OtpDeliveryPort` | Fetches the one-time OTP code for EV-014, EV-041 and EV-100 | Identity & Access internal delivery endpoint |

### Infrastructure layer

- **Novu (self-hosted).** One workflow per notification type, with email, in-app and SMS steps and a digest step. Its WebSocket in-app inbox is embedded in the front end (SRS 4.4).
- **Providers.** An SMTP provider with SPF, DKIM and DMARC, and a licensed SMS aggregator with a registered sender ID.
- **Module schema `notification`** in PostgreSQL: the trigger catalogue, SMS opt-in consent records and a delivery-log mirror. The mirror keeps the FR-147 and FR-159 logs under the platform's own retention rules, whatever the adopted product does.

### Interface layer

- Event consumers.
- REST under `/api/v1/notifications`.
- A WebSocket for real-time notifications.
- The SMS gateway receipt webhook.
- The unsubscribe link endpoint.

## 3. Domain model

**Aggregates and invariants.**

- **Choosing channels**
  - A message is sent only on channels the recipient allows (FR-145, FR-153). The exception is security messages (OTP, password reset, credential reset), which are always sent.
  - SMS is sent only for essential types, and only to users who opted in (FR-157, FR-158). OTP and password reset SMS are allowed without opt-in (FR-156).
  - Every message uses the recipient's preferred language. When that template version is missing, it falls back to the other language with an alert.
- **Email**
  - Every non-transactional email has an unsubscribe link and the sender's identity (FR-148).
- **Logging**
  - Every email and SMS gets a `DeliveryLog` entry, and its status changes are recorded (FR-147, FR-159).
- **Templates**
  - A template must keep the dynamic fields that its notification type provides. A missing field fails validation at save time.

```mermaid
classDiagram
  class Notification {
    <<AggregateRoot>>
    +NotificationId id
    +UserAccountId recipient
    +NotificationType type
    +Channel channel
    +Locale locale
    +NotificationStatus status
    +bool digest
    +Url actionLink
    +markRead()
    +delete()
  }
  class NotificationTemplate {
    <<AggregateRoot>>
    +NotificationType type
    +Channel channel
    +LocalizedText subject
    +LocalizedText body
    +Set~String~ dynamicFields
    +int version
    +edit(LocalizedText subject, LocalizedText body)
  }
  class NotificationPreference {
    <<AggregateRoot>>
    +UserAccountId userAccountId
    +Map~NotificationCategory, ChannelSetting~ settings
    +bool smsOptedIn
    +MobileNumber smsNumber
    +update(Map~NotificationCategory, ChannelSetting~ settings)
    +optInToSms(MobileNumber number)
  }
  class DeliveryLog {
    <<AggregateRoot>>
    +NotificationId notificationId
    +Channel channel
    +String providerMessageId
    +List~DeliveryStatusChange~ statuses
    +record(DeliveryStatusChange change)
  }
  class Channel {
    <<ValueObject>>
    +ChannelKind kind
  }
  class EssentialSmsPolicy {
    <<DomainService>>
    +allows(NotificationType type, NotificationPreference preference) bool
  }
  Notification --> NotificationTemplate : rendered from
  Notification --> Channel
  Notification ..> NotificationPreference : filtered by
  DeliveryLog --> Notification
  EssentialSmsPolicy ..> NotificationPreference
```

## 4. Commands, events and policies

**Commands and the events they produce (owned events).**

| ID | Domain event | Command | Actor / trigger | Aggregate | Integration event? Consumers | SRS | Pivotal |
|---|---|---|---|---|---|---|---|
| EV-008 | Notification Template Customised | Edit Notification Template | MoL/PEF Administrator | NotificationTemplate | N | FR-144 | N |
| EV-015 | SMS Sent | Send SMS | Policy PO-02 | Notification (SMS channel) | N | FR-156, FR-158, FR-160 | N |
| EV-016 | SMS Delivery Status Recorded | Record SMS Delivery Status | SMS Gateway | DeliveryLog | N | FR-159 | N |
| EV-038 | Notification Preferences Updated | Update Notification Preferences | Any signed-in user | NotificationPreference | N | FR-145, FR-153, FR-146 | N |
| EV-039 | SMS Notifications Opted In | Opt In to SMS Notifications | Any signed-in user | NotificationPreference | N | FR-157 | N |
| EV-108 | Email Notification Sent | Send Email Notification | Policy PO-16 | Notification (email channel) | N | FR-143, FR-144, FR-147, FR-148 | N |
| EV-109 | Email Digest Sent | Send Email Digest | Time (scheduler) | Notification (digest) | N | FR-146, FR-147 | N |
| EV-110 | In-App Notification Delivered | Deliver In-App Notification | Policy PO-16 | Notification (in-app channel) | N | FR-149, FR-150, FR-152, FR-154 | N |
| EV-111 | Notification Marked as Read | Mark Notification as Read | Any signed-in user | Notification | N | FR-155 | N |
| EV-112 | Notification Deleted | Delete Notification | Any signed-in user | Notification | N | FR-155 | N |

Basis noted in the Event Storming for these events:

- EV-015 SMS Sent: SRS. The SMS Gateway delivers the message.
- EV-108 Email Notification Sent: SRS. The Email Service delivers the message (assumption: an external mail service).

**Events consumed from other contexts.**

| ID | Event consumed | Published by | Reaction in this context |
|---|---|---|---|
| EV-014 | Activation OTP Issued | Identity & Access | PO-02: Whenever an activation or password-reset OTP is issued, then send it by SMS. |
| EV-031 | Profile Completion Prompted | Job Seeker Profile | PO-16: Whenever an event must reach a user (new recommendations, shortlist, verification outcome, saved-search match, profile prompt, scheduled report, performance alert, credential reset), then notify them on their preferred channels, immediately or in the digest. |
| EV-041 | Employer Activation OTP Issued | Identity & Access | PO-02: Whenever an activation or password-reset OTP is issued, then send it by SMS. |
| EV-049 | Automatic Verification Failed | Employer Verification | PO-16: Whenever an event must reach a user (new recommendations, shortlist, verification outcome, saved-search match, profile prompt, scheduled report, performance alert, credential reset), then notify them on their preferred channels, immediately or in the digest. |
| EV-052 | Employer Verification Rejected | Employer Verification | PO-16: Whenever an event must reach a user (new recommendations, shortlist, verification outcome, saved-search match, profile prompt, scheduled report, performance alert, credential reset), then notify them on their preferred channels, immediately or in the digest. |
| EV-053 | Verified Employer Badge Granted | Employer Verification | PO-16: Whenever an event must reach a user (new recommendations, shortlist, verification outcome, saved-search match, profile prompt, scheduled report, performance alert, credential reset), then notify them on their preferred channels, immediately or in the digest. |
| EV-090 | Candidate Shortlist Generated | Matching | PO-16: Whenever an event must reach a user (new recommendations, shortlist, verification outcome, saved-search match, profile prompt, scheduled report, performance alert, credential reset), then notify them on their preferred channels, immediately or in the digest. |
| EV-091 | Job Recommendations Generated | Recommendation | PO-16: Whenever an event must reach a user (new recommendations, shortlist, verification outcome, saved-search match, profile prompt, scheduled report, performance alert, credential reset), then notify them on their preferred channels, immediately or in the digest. |
| EV-092 | Weekly Job Recommendations Compiled | Recommendation | PO-16: Whenever an event must reach a user (new recommendations, shortlist, verification outcome, saved-search match, profile prompt, scheduled report, performance alert, credential reset), then notify them on their preferred channels, immediately or in the digest. |
| EV-093 | Candidate Recommendations Generated | Recommendation | PO-16: Whenever an event must reach a user (new recommendations, shortlist, verification outcome, saved-search match, profile prompt, scheduled report, performance alert, credential reset), then notify them on their preferred channels, immediately or in the digest. |
| EV-100 | Password Reset Requested | Identity & Access | PO-02: Whenever an activation or password-reset OTP is issued, then send it by SMS. |
| EV-105 | New Matching Job Found for Saved Search | Job Search & Discovery | PO-16: Whenever an event must reach a user (new recommendations, shortlist, verification outcome, saved-search match, profile prompt, scheduled report, performance alert, credential reset), then notify them on their preferred channels, immediately or in the digest. |
| EV-118 | Account Credentials Reset by Administrator | Administration & Moderation | PO-16: Whenever an event must reach a user (new recommendations, shortlist, verification outcome, saved-search match, profile prompt, scheduled report, performance alert, credential reset), then notify them on their preferred channels, immediately or in the digest. |
| EV-129 | Periodic Labour Market Report Generated | Labour Market Analytics | PO-16: Whenever an event must reach a user (new recommendations, shortlist, verification outcome, saved-search match, profile prompt, scheduled report, performance alert, credential reset), then notify them on their preferred channels, immediately or in the digest. |
| EV-135 | Scheduled Report Distributed | Report Builder | PO-16: Whenever an event must reach a user (new recommendations, shortlist, verification outcome, saved-search match, profile prompt, scheduled report, performance alert, credential reset), then notify them on their preferred channels, immediately or in the digest. |
| EV-141 | Performance Alert Raised | System Performance Monitoring | PO-16: Whenever an event must reach a user (new recommendations, shortlist, verification outcome, saved-search match, profile prompt, scheduled report, performance alert, credential reset), then notify them on their preferred channels, immediately or in the digest. |

**Policies owned by this context.**

| ID | Policy | Triggered by | Command issued | Resulting events | Basis |
|---|---|---|---|---|---|
| PO-02 | Whenever an activation or password-reset OTP is issued, then send it by SMS. | EV-014 Activation OTP Issued; EV-041 Employer Activation OTP Issued; EV-100 Password Reset Requested | Send SMS | EV-015 SMS Sent | SRS |
| PO-03 | Whenever an SMS is sent, then record its delivery status from the gateway. | EV-015 SMS Sent | Record SMS Delivery Status | EV-016 SMS Delivery Status Recorded | SRS |
| PO-16 | Whenever an event must reach a user (new recommendations, shortlist, verification outcome, saved-search match, profile prompt, scheduled report, performance alert, credential reset), then notify them on their preferred channels, immediately or in the digest. | EV-091 Job Recommendations Generated; EV-092 Weekly Job Recommendations Compiled; EV-093 Candidate Recommendations Generated; EV-090 Candidate Shortlist Generated; EV-053 Verified Employer Badge Granted; EV-052 Employer Verification Rejected; EV-105 New Matching Job Found for Saved Search; EV-031 Profile Completion Prompted; EV-135 Scheduled Report Distributed; EV-141 Performance Alert Raised; EV-118 Account Credentials Reset by Administrator; EV-049 Automatic Verification Failed; EV-129 Periodic Labour Market Report Generated | Send Email Notification; Deliver In-App Notification | EV-108 Email Notification Sent; EV-110 In-App Notification Delivered | SRS |

**End-to-end flows this context takes part in.**

- **FL-01 Job seeker onboarding to first match**: steps 3 (SMS Sent), 17 (In-App Notification Delivered).
- **FL-02 Employer registration and verification**: steps 3 (SMS Sent), 14 (Email Notification Sent).
- **FL-03 Employer job posting to shortlist**: steps 9 (In-App Notification Delivered).
- **FL-07 Job search with saved-search alert**: steps 9 (Email Notification Sent).
- **FL-09 Activity to labour market report**: steps 7 (Email Notification Sent).
- **FL-10 Password reset**: steps 2 (SMS Sent), 3 (SMS Delivery Status Recorded).
- **FL-12 Matching quality monitoring**: steps 4 (In-App Notification Delivered).

## 5. API design

**REST endpoints.** Base path `/api/v1/notifications`. Each endpoint below is a separate list item.

- **`GET /`**
  - Request: `cursor`, `unreadOnly`, `type`.
  - Response: `[{ notificationId, type, indicator, title, body, actionLink, createdAt, read }]`.
  - Role: any signed-in user (own).
  - Stories: US-151, US-152.
- **`POST /{notificationId}/read`**
  - Response: `200`.
  - Role: owner.
  - Story: US-155.
- **`DELETE /{notificationId}`**
  - Response: `204`.
  - Role: owner.
  - Story: US-155.
- **`WS /ws/notifications`**
  - Pushes new in-app notifications and unread counts in real time.
  - Role: any signed-in user.
  - Story: US-152.
- **`GET /preferences`**
  - Response: `{ categories: [{ category, email, inApp, emailMode: Immediate / Digest }], sms: { optedIn, mobileMasked } }`.
  - Role: any signed-in user.
  - Stories: US-148, US-154.
- **`PUT /preferences`**
  - Request: category settings.
  - Response: `200`.
  - Role: any signed-in user.
  - Stories: US-148, US-154.
- **`POST /preferences/sms-opt-in`**
  - Request: `{ mobile, consent: true }`.
  - Response: `200`. **Assumption**: the mobile is confirmed by OTP when it differs from the account's mobile.
  - Role: any signed-in user.
  - Story: US-158.
- **`GET /unsubscribe?token=`**
  - Response: a confirmation page; the category is turned off.
  - Role: `Guest` (signed token).
  - Story: US-150.
- **`GET /templates`**
  - Response: the templates by type and channel.
  - Role: `Administrator`.
  - Story: US-147.
- **`PUT /templates/{type}/{channel}`**
  - Request: `{ subject{ar,en}, body{ar,en} }` with `If-Match`.
  - Response: `200`, or `422` for an unknown or missing dynamic field.
  - Role: `Administrator`.
  - Story: US-147.
- **`GET /delivery-logs`**
  - Request: `channel`, `status`, `recipient`, `from`, `to`.
  - Response: the log entries (contact data masked).
  - Role: `Administrator`.
  - Stories: US-149, US-160.
- **`POST /sms-delivery-receipts`**
  - Request: the gateway's delivery receipt (signed).
  - Response: `204`.
  - Role: the SMS gateway (signature verified).
  - Stories: US-160, US-161.

**Integration events published.**

This context publishes no integration events (no other context reacts to its events).

**Integration events consumed.**

| Event | Message type | Publisher | Payload fields (defined in the publisher design) |
|---|---|---|---|
| EV-014 Activation OTP Issued | `identity-access.ActivationOTPIssued.v1` | Identity & Access | `otpChallengeId`, `userAccountId`, `purpose` (Activation), `expiresAt`, `locale` (the code itself is fetched once through the internal delivery endpoint) |
| EV-031 Profile Completion Prompted | `job-seeker-profile.ProfileCompletionPrompted.v1` | Job Seeker Profile | `jobSeekerId`, `completionPercentage`, `missingSections[]`, `suggestedAreas[]` (FR-08 broader opportunities) |
| EV-041 Employer Activation OTP Issued | `identity-access.EmployerActivationOTPIssued.v1` | Identity & Access | `otpChallengeId`, `userAccountId`, `purpose` (EmployerActivation), `expiresAt`, `locale` |
| EV-049 Automatic Verification Failed | `employer-verification.AutomaticVerificationFailed.v1` | Employer Verification | `verificationRequestId`, `employerId`, `companyName{ar,en}`, `failureReasons[]` (Mismatch / NotFound / Unavailable per field), `checkedAt` |
| EV-052 Employer Verification Rejected | `employer-verification.EmployerVerificationRejected.v1` | Employer Verification | `verificationRequestId`, `employerId`, `reasonCode`, `decidedBy`, `decidedAt` |
| EV-053 Verified Employer Badge Granted | `employer-verification.VerifiedEmployerBadgeGranted.v1` | Employer Verification | `employerId`, `verificationRequestId`, `method` (Automatic / Manual), `grantedAt` |
| EV-090 Candidate Shortlist Generated | `matching.CandidateShortlistGenerated.v1` | Matching | `jobPostingId`, `employerId?`, `shortlistSize`, `entries[]` (`jobSeekerId`, `matchPercentage`, `rank`), `generatedAt` |
| EV-091 Job Recommendations Generated | `recommendation.JobRecommendationsGenerated.v1` | Recommendation | `jobSeekerId`, `recommendationVersion`, `entries[]` (`jobPostingId`, `score`, `rank`, `reasons[]`; top 20), `newSinceLastVersion[]` (job posting IDs, so Notification only notifies new ones), `titles{jobPostingId: {ar, en}}` |
| EV-092 Weekly Job Recommendations Compiled | `recommendation.WeeklyJobRecommendationsCompiled.v1` | Recommendation | `jobSeekerId`, `weekStart`, `jobPostingIds[]` (top 10), `titles{jobPostingId: {ar, en}}` |
| EV-093 Candidate Recommendations Generated | `recommendation.CandidateRecommendationsGenerated.v1` | Recommendation | `jobPostingId`, `employerId`, `recommendationVersion`, `candidateCount`, `newCandidateCount`, `jobTitle{ar, en}` |
| EV-100 Password Reset Requested | `identity-access.PasswordResetRequested.v1` | Identity & Access | `otpChallengeId`, `userAccountId`, `purpose` (PasswordReset), `expiresAt`, `locale` |
| EV-105 New Matching Job Found for Saved Search | `job-search.NewMatchingJobFoundForSavedSearch.v1` | Job Search & Discovery | `savedSearchId`, `jobSeekerId`, `jobPostingId`, `jobTitle{ar,en}`, `frequency`, `foundAt` |
| EV-118 Account Credentials Reset by Administrator | `administration.AccountCredentialsResetByAdministrator.v1` | Administration & Moderation | `userAccountId`, `adminActionId`, `resetKind` (Password / MultiFactor), `requestedBy`, `requestedAt` |
| EV-129 Periodic Labour Market Report Generated | `labour-market-analytics.PeriodicLabourMarketReportGenerated.v1` | Labour Market Analytics | `reportId`, `period`, `reportType` (Monthly / Quarterly / Annual), `title{ar,en}`, `audience` (GovernmentStakeholders), `formats[]`, `generatedAt` |
| EV-135 Scheduled Report Distributed | `report-builder.ScheduledReportDistributed.v1` | Report Builder | `reportScheduleId`, `savedReportId`, `runId`, `title{ar,en}`, `recipientUserAccountIds[]`, `format`, `exportId` (recipients download through a signed link, not an attachment), `distributedAt` |
| EV-141 Performance Alert Raised | `performance-monitoring.PerformanceAlertRaised.v1` | System Performance Monitoring | `alertId`, `alertRuleId`, `severity`, `metricName`, `observedValue`, `threshold`, `summary{ar,en}`, `recipientsGroup`, `startedAt` |

## 6. Data model

**Adopted service store.** Novu keeps subscribers, workflows, templates, preferences, the in-app feed and its activity log in its own database and cache. That store belongs to this context only.

**Module schema `notification`:**

| Table | Key fields | Notes |
|---|---|---|
| `notification_trigger` | `event_type` (PK), `workflow_key`, `recipient_rule`, `default_channels[]`, `sms_essential`, `category`, `enabled` | The catalogue above, editable by administrators. |
| `sms_opt_in` | `user_account_id` (PK), `mobile`*, `opted_in`, `consent_text_version`, `recorded_at` | FR-157, NFR-40. |
| `delivery_log_entry` | `id`, `notification_id`, `channel`, `recipient_user_account_id`, `notification_type`, `provider_message_id`, `status`, `status_at`, `error?` | FR-147, FR-159. **Assumption**: retention 12 months. |
| `inbox_message` | standard | No outbox: this context publishes no integration events. |

`*` = encrypted.

## 7. Integration

| This context is | Counterpart | Pattern | Source | What flows | Implementation |
|---|---|---|---|---|---|
| Downstream (consumer) | Identity & Access | Open Host Service / Conformist; Domain events -> Open Host Service | Context Map #16; Context Map #21 | Authenticated user, roles and permissions. Events: EV-014 Activation OTP Issued, EV-041 Employer Activation OTP Issued, EV-100 Password Reset Requested | EV-014, EV-041 and EV-100 trigger PO-02, which sends the OTP by SMS. The code is fetched once through `OtpDeliveryPort`. User account IDs, locales and contact details are resolved through `RecipientDirectoryPort`. Tokens identify the user for the notification centre. |
| Downstream (consumer) | Job Seeker Profile | Domain events -> Open Host Service | Context Map #21 | Events: EV-031 Profile Completion Prompted | **Domain events → Open Host Service** (Context Map #21). Notification subscribes to the publisher's integration events. Each event names the party to notify and carries display-safe fields (README 3.2), and the trigger catalogue maps it to a workflow. Notification is conformist: it never asks the publisher to change, and a new notifiable event needs only a catalogue row and a template. |
| Downstream (consumer) | Employer Verification | Domain events -> Open Host Service | Context Map #21 | Events: EV-049 Automatic Verification Failed, EV-052 Employer Verification Rejected, EV-053 Verified Employer Badge Granted | **Domain events → Open Host Service** (Context Map #21). Notification subscribes to the publisher's integration events. Each event names the party to notify and carries display-safe fields (README 3.2), and the trigger catalogue maps it to a workflow. Notification is conformist: it never asks the publisher to change, and a new notifiable event needs only a catalogue row and a template. |
| Downstream (consumer) | Matching | Domain events -> Open Host Service | Context Map #21 | Events: EV-090 Candidate Shortlist Generated | **Domain events → Open Host Service** (Context Map #21). Notification subscribes to the publisher's integration events. Each event names the party to notify and carries display-safe fields (README 3.2), and the trigger catalogue maps it to a workflow. Notification is conformist: it never asks the publisher to change, and a new notifiable event needs only a catalogue row and a template. |
| Downstream (consumer) | Recommendation | Domain events -> Open Host Service | Context Map #21 | Events: EV-091 Job Recommendations Generated, EV-092 Weekly Job Recommendations Compiled, EV-093 Candidate Recommendations Generated | **Domain events → Open Host Service** (Context Map #21). Notification subscribes to the publisher's integration events. Each event names the party to notify and carries display-safe fields (README 3.2), and the trigger catalogue maps it to a workflow. Notification is conformist: it never asks the publisher to change, and a new notifiable event needs only a catalogue row and a template. |
| Downstream (consumer) | Job Search & Discovery | Domain events -> Open Host Service | Context Map #21 | Events: EV-105 New Matching Job Found for Saved Search | **Domain events → Open Host Service** (Context Map #21). Notification subscribes to the publisher's integration events. Each event names the party to notify and carries display-safe fields (README 3.2), and the trigger catalogue maps it to a workflow. Notification is conformist: it never asks the publisher to change, and a new notifiable event needs only a catalogue row and a template. |
| Downstream (consumer) | Administration & Moderation | Domain events -> Open Host Service | Context Map #21 | Events: EV-118 Account Credentials Reset by Administrator | **Domain events → Open Host Service** (Context Map #21). Notification subscribes to the publisher's integration events. Each event names the party to notify and carries display-safe fields (README 3.2), and the trigger catalogue maps it to a workflow. Notification is conformist: it never asks the publisher to change, and a new notifiable event needs only a catalogue row and a template. |
| Downstream (consumer) | Labour Market Analytics | Domain events -> Open Host Service | Context Map #21 | Events: EV-129 Periodic Labour Market Report Generated | **Domain events → Open Host Service** (Context Map #21). Notification subscribes to the publisher's integration events. Each event names the party to notify and carries display-safe fields (README 3.2), and the trigger catalogue maps it to a workflow. Notification is conformist: it never asks the publisher to change, and a new notifiable event needs only a catalogue row and a template. |
| Downstream (consumer) | Report Builder | Domain events -> Open Host Service | Context Map #21 | Events: EV-135 Scheduled Report Distributed | **Domain events → Open Host Service** (Context Map #21). Notification subscribes to the publisher's integration events. Each event names the party to notify and carries display-safe fields (README 3.2), and the trigger catalogue maps it to a workflow. Notification is conformist: it never asks the publisher to change, and a new notifiable event needs only a catalogue row and a template. |
| Downstream (consumer) | System Performance Monitoring | Domain events -> Open Host Service | Context Map #21 | Events: EV-141 Performance Alert Raised | **Domain events → Open Host Service** (Context Map #21). Notification subscribes to the publisher's integration events. Each event names the party to notify and carries display-safe fields (README 3.2), and the trigger catalogue maps it to a workflow. Notification is conformist: it never asks the publisher to change, and a new notifiable event needs only a catalogue row and a template. |

## 8. Non-functional concerns

| Concern | SRS | How this context meets it |
|---|---|---|
| Real time | FR-150, SRS 4.4 | WebSocket in-app delivery within seconds of the event. |
| Compliance | FR-148, FR-160, NFR-118 | Unsubscribe links. SPF, DKIM and DMARC. A registered SMS sender ID. Quiet hours for non-OTP SMS. Consent records for SMS opt-in. |
| Privacy | NFR-31, NFR-39 | Contact details are resolved at send time and not copied into events. Delivery logs mask contact data for administrators. |
| Reliability | NFR-58, NFR-69 | Idempotent consumers. Provider retries with backoff. Fallback from SMS to email for non-OTP messages when the gateway is down. Failed deliveries are alerted (NFR-134). |
| Arabic and English | NFR-85, NFR-87, NFR-89 | Every template exists in both languages. RTL email layouts. A missing translation raises an alert before release. |
| Culture | NFR-155, NFR-158 | Template wording is reviewed for cultural and gender sensitivity. |
| Cost control | FR-158 | `EssentialSmsPolicy` and per-user SMS rate caps. |

## 9. Build, buy or adopt

**Adopt Novu (self-hosted, open source).** It covers templates, per-subscriber preferences, digests (FR-146), the in-app inbox with real-time delivery (FR-149 to FR-155), and email and SMS providers with activity logs (FR-147, FR-159).

- It brings its own document database and cache. That is the price of adoption; **Assumption**: acceptable to MoL operations.
- If not, a thin in-house delivery module on the platform's own database plus the providers' APIs is the fallback. The domain and application layers above stay the same behind `NotificationServicePort`.

**Buy:** an email delivery service (SMTP) and an SMS aggregator licensed for Palestinian operators.

**Keep in-house** (thin):

- the trigger catalogue and recipient resolution;
- the essential-SMS policy;
- the OTP fetch-once flow;
- SMS opt-in consent;
- the delivery-log mirror and its retention.

## 10. Open questions

**Event Storming hotspots affecting this context.**

| ID | Hotspot | SRS | Why it matters |
|---|---|---|---|
| HS-25 | How are weekly recommendations (FR-151) delivered: email, in-app or both, and do they honour notification preferences (FR-145, FR-153)? | FR-145, FR-151, FR-153 | FR-151 sits in In-App Notifications but its content comes from Recommendation. |
| HS-26 | Which events qualify as 'essential' for SMS (FR-158) beyond registration codes and password reset (FR-156)? | FR-156, FR-158, FR-160 | SMS costs money and is limited by regulation (FR-160); the list of SMS-worthy events must be agreed. |

**New questions from this design.**

1. **Operating the adopted product.** Is operating the notification service's own database and cache acceptable to MoL operations, or should a thin in-house sender be built?
2. **SMS provider.** Which SMS aggregator and sender ID will be used? Who pays per message? Are Gaza and West Bank mobile networks both covered (NFR-162)?
3. **Digest timing.** At what time and how often are digests sent (FR-146)?
