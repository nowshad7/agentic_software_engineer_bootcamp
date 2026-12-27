# Technical Design: Content & Help Center

| Field | Value |
|---|---|
| Bounded Context | Content & Help Center |
| Domain | Content Management (Generic) |
| SRS | section 3.7.1, 3.7.2; FR-161 to FR-174 |
| Key aggregates / entities (Context Map) | Article, Category / Tag, FaqEntry, HelpTopic, GuidedTour, HelpFeedback |
| User stories | 13 (13 Must = SRS SHALL, Phase 1; 0 Should = SRS SHOULD, Phase 2) |
| Domain events owned | 5 (0 integration events) |
| Events consumed from other contexts | 2 |
| Module / message prefix | `content-help-center` |

_Sources: Annex A SRS (Sections 3 to 6), `01_Context_Map/Bounded Contexts.md`, `03_Event_Storming/Event Storming.xlsx`, `02_User_Stories/Content & Help Center/`. Conventions shared by every context are in [the Technical Design README](../README.md). Anything not stated in those sources is marked **Assumption**._

## 1. Purpose and scope

**Responsibility.** Content & Help Center publishes the platform's editorial and help content.

- **News and updates.** A CMS (FR-161) for creating and publishing articles and announcements (FR-162), with rich text and media (FR-163), categories and tags (FR-164), relevant news on dashboards (FR-165), and a searchable archive (FR-166).
- **Help.** An FAQ and help centre, plus a library of laws, regulations and contract types (FR-167). Help is organised by topic and role (FR-168), searchable (FR-169), context-sensitive (FR-170) and updatable by administrators (FR-171).
- **Learning aids.** Feedback on help content (FR-172), guided tours for new users (FR-173), and video and interactive help (FR-174).

It also supplies the dynamic homepage content, including sector news and career advice (SRS 4.1).

**Domain and type.** It belongs to Content Management, a **Generic** domain. **Adopt a headless CMS** (Context Map).

- A thin module adds what a CMS does not know: platform roles and profiles, guided tour state, help feedback, and domain events.
- It publishes no integration events.
- It consumes only account activation, which triggers guided tours.

**In scope (user stories).**

| ID | Story | Actor | Priority | SRS |
|---|---|---|---|---|
| [US-162](../../02_User_Stories/Content%20%26%20Help%20Center/US-162%20Publish%20News%20Articles%20and%20Announcements.md) | Publish News Articles and Announcements | MoL / PEF Administrator | Must | FR-161, FR-162 |
| [US-163](../../02_User_Stories/Content%20%26%20Help%20Center/US-163%20Rich%20Text%2C%20Images%20and%20Embedded%20Media%20in%20Content.md) | Rich Text, Images and Embedded Media in Content | MoL / PEF Administrator | Must | FR-163 |
| [US-164](../../02_User_Stories/Content%20%26%20Help%20Center/US-164%20Categorise%20and%20Tag%20Content.md) | Categorise and Tag Content | MoL / PEF Administrator | Must | FR-164 |
| [US-165](../../02_User_Stories/Content%20%26%20Help%20Center/US-165%20Relevant%20News%20on%20My%20Dashboard.md) | Relevant News on My Dashboard | Job Seeker | Must | FR-165 |
| [US-166](../../02_User_Stories/Content%20%26%20Help%20Center/US-166%20Search%20the%20News%20Archive.md) | Search the News Archive | Job Seeker | Must | FR-166 |
| [US-167](../../02_User_Stories/Content%20%26%20Help%20Center/US-167%20FAQ%20and%20Help%20Centre%20by%20Topic%20and%20Role.md) | FAQ and Help Centre by Topic and Role | Job Seeker | Must | FR-167, FR-168 |
| [US-168](../../02_User_Stories/Content%20%26%20Help%20Center/US-168%20Laws%2C%20Regulations%20and%20Contract%20Types%20Library.md) | Laws, Regulations and Contract Types Library | Job Seeker | Must | FR-167 |
| [US-169](../../02_User_Stories/Content%20%26%20Help%20Center/US-169%20Search%20Help%20Content.md) | Search Help Content | Job Seeker | Must | FR-169 |
| [US-170](../../02_User_Stories/Content%20%26%20Help%20Center/US-170%20Context-Sensitive%20Help.md) | Context-Sensitive Help | Job Seeker | Must | FR-170 |
| [US-171](../../02_User_Stories/Content%20%26%20Help%20Center/US-171%20Update%20Help%20Content.md) | Update Help Content | MoL / PEF Administrator | Must | FR-171 |
| [US-172](../../02_User_Stories/Content%20%26%20Help%20Center/US-172%20Rate%20Help%20Content.md) | Rate Help Content | Job Seeker | Must | FR-172 |
| [US-173](../../02_User_Stories/Content%20%26%20Help%20Center/US-173%20Guided%20Tours%20for%20New%20Users.md) | Guided Tours for New Users | Job Seeker | Must | FR-173 |
| [US-174](../../02_User_Stories/Content%20%26%20Help%20Center/US-174%20Videos%20and%20Interactive%20Help%20Guides.md) | Videos and Interactive Help Guides | Job Seeker | Must | FR-174 |

**Out of scope.**
- *Notifications about new content.* Not required by the SRS. A future addition would be a Notification trigger on EV-009.
- *Job postings and company pages.* Those are Job Posting and Employer Account & Company Profile.
- *Taxonomy and reference data.* That is Skills & Occupation Taxonomy. The contract-types *library* here is explanatory legal content; the contract-type *codes* belong to the taxonomy.

## 2. Clean Architecture layers

```mermaid
flowchart TB
  subgraph InterfaceLayer["Interface layer"]
    InterfaceItems["ContentController (REST read API: news, archive, help, legal library, context help)<br/>HelpFeedbackController (REST)<br/>GuidedTourController (REST)<br/>CmsWebhookReceiver (publish, unpublish, update)<br/>ActivationEventConsumer"]
  end
  subgraph ApplicationLayer["Application layer"]
    ApplicationItems["PublishArticleHandler (from CMS webhook)<br/>ArchiveArticleHandler<br/>UpdateHelpContentHandler<br/>OfferGuidedTourHandler<br/>RateHelpContentHandler<br/>ShowArticleOnDashboardsHandler<br/>RecordTourProgressHandler<br/>Query handlers (dashboard news, help by role, search, context help)<br/>Ports: CmsContentPort, ContentSearchPort, AudienceProfilePort"]
  end
  subgraph DomainLayer["Domain layer"]
    DomainItems["Article<br/>Category<br/>Tag<br/>FaqEntry<br/>HelpTopic<br/>GuidedTour<br/>HelpFeedback<br/>DashboardRelevancePolicy<br/>Repository interfaces"]
  end
  subgraph InfrastructureLayer["Infrastructure layer"]
    InfrastructureItems["Strapi headless CMS (content types, internationalisation, media library, roles)<br/>Object storage and video streaming for media<br/>OpenSearch index for news and help search<br/>Job Seeker Profile and Employer Account clients<br/>PostgreSQL (tour progress, feedback, dashboard feed cache)<br/>Inbox"]
  end
  InterfaceLayer -->|calls use cases| ApplicationLayer
  ApplicationLayer -->|loads and saves aggregates, raises events| DomainLayer
  InfrastructureLayer -.->|implements repository and port interfaces| DomainLayer
  InfrastructureLayer -.->|implements application ports| ApplicationLayer
```

Dependencies point inwards only: the Domain layer depends on nothing; Application depends on Domain; Interface and Infrastructure depend on Application and Domain abstractions, never the reverse.

### Domain layer

Editorial content is authored and stored in the CMS. The module's domain covers the platform-specific rules around it.

| Building block | Name | Notes |
|---|---|---|
| Aggregate (CMS content type) | `Article` | Title, body (rich text with images and embedded media), categories, tags, audience (roles, and optional sectors and locations for FR-165), status (Draft, Published, Archived), publish date. Arabic and English variants. |
| Aggregates (CMS content types) | `Category` / `Tag` | Classification for articles and help (FR-164). |
| Aggregate (CMS content type) | `FaqEntry` | Question, answer, topic, roles. |
| Aggregate (CMS content type) | `HelpTopic` | Help article, video or interactive guide (FR-174). It has a topic, roles (FR-168) and context keys (page or feature identifiers, for FR-170). A `LegalDocument` subtype holds laws, regulations and contract types (FR-167). |
| Aggregate | `GuidedTour` | Tour definition (in the CMS): key, role, steps bound to UI anchors. Per-user progress (in the module): Offered, Completed, Dismissed. |
| Aggregate | `HelpFeedback` | A "was this helpful?" vote and an optional comment, per help topic and user (FR-172). |
| Domain service | `DashboardRelevancePolicy` | Selects published articles for a user's dashboard from their role, sector interests and location (FR-165, PO-50). |
| Domain events | EV-009, EV-010, EV-011, EV-020, EV-113 | All internal: no other context consumes them. |
| Repository interfaces | `TourProgressRepository`, `HelpFeedbackRepository`, `DashboardFeedRepository` | CMS content is reached through `CmsContentPort`. |

### Application layer

| Use case (handler) | Kind | Event Storming command | Stories | Emits |
|---|---|---|---|---|
| `PublishArticleHandler` | Command (an administrator publishes in the CMS; the webhook confirms) | Publish Article | US-162, US-163, US-164 | EV-009 Article Published |
| `ShowArticleOnDashboardsHandler` | Command (from PO-50) | Show Article on Dashboards | US-165 | none (updates the dashboard feed) |
| `ArchiveArticleHandler` | Command | Archive Article | US-166 | EV-010 Article Archived |
| `UpdateHelpContentHandler` | Command (help, FAQ, legal library and multimedia edits, confirmed by webhook) | Update Help Content | US-167, US-168, US-171, US-174 | EV-011 Help Content Updated |
| `OfferGuidedTourHandler` | Command (from PO-04) | Offer Guided Tour | US-173 | EV-020 Guided Tour Offered |
| `RecordTourProgressHandler` | Command | - | US-173 | none |
| `RateHelpContentHandler` | Command | Rate Help Content | US-172 | EV-113 Help Feedback Submitted |
| `SearchNewsArchiveQueryHandler` | Query | - | US-166 | - |
| `GetHelpByTopicAndRoleQueryHandler` | Query | - | US-167, US-168 | - |
| `SearchHelpQueryHandler` | Query (FR-169: a read model, no event) | - | US-169 | - |
| `GetContextHelpQueryHandler` | Query (FR-170: a read model, no event) | - | US-170 | - |
| `GetDashboardNewsQueryHandler` | Query | - | US-165 | - |

**Ports (driven).**

| Port | Purpose | Adapter |
|---|---|---|
| `CmsContentPort` | Reads published content by locale; reads tour definitions | Strapi REST API (read-only token) |
| `ContentSearchPort` | Full-text search of news and help in Arabic and English | OpenSearch `content` index, fed by CMS webhooks |
| `AudienceProfilePort` | A user's role, sector interests and location for dashboard relevance | Token claims plus the Job Seeker Profile and Employer Account queries |

### Infrastructure layer

**Strapi (self-hosted)** holds the content types above, with:

- the internationalisation plugin (Arabic and English entries);
- the media library on object storage;
- editor and publisher roles for MoL/PEF content staff;
- draft and publish workflow;
- webhooks on publish, unpublish and update.

**Videos** are stored in object storage and streamed with captions and transcripts (NFR-82).

**Module schema `content_help_center`** holds tour progress, help feedback and the cached dashboard feed.

### Interface layer

- Public read REST under `/api/v1/content`, cache-friendly for SEO pages.
- The CMS webhook receiver.
- A consumer for EV-017 and EV-042.

## 3. Domain model

**Aggregates and invariants.**

- **`Article`**
  - Only Published articles are public.
  - Archived articles leave the dashboards but stay in the searchable archive (FR-166).
  - Every published item has at least one category, and both language variants or an explicit single-language flag.
- **`HelpTopic`**
  - Belongs to at least one role (FR-168).
  - Context keys are unique per role, so a page resolves to one help topic (FR-170).
- **`GuidedTour`**
  - Offered at most once per user and tour, unless the user restarts it.
- **`HelpFeedback`**
  - One vote per user and topic. A new vote replaces the old.

```mermaid
classDiagram
  class Article {
    <<AggregateRoot>>
    +ArticleId id
    +LocalizedText title
    +LocalizedRichText body
    +List~Category~ categories
    +List~Tag~ tags
    +Audience audience
    +ContentStatus status
    +Instant publishedAt
    +archive()
  }
  class Category {
    <<Entity>>
    +String key
    +LocalizedText name
  }
  class Tag {
    <<Entity>>
    +String key
    +LocalizedText name
  }
  class FaqEntry {
    <<AggregateRoot>>
    +LocalizedText question
    +LocalizedRichText answer
    +String topic
    +Set~String~ roles
  }
  class HelpTopic {
    <<AggregateRoot>>
    +HelpTopicId id
    +LocalizedText title
    +LocalizedRichText content
    +HelpMediaKind mediaKind
    +Set~String~ roles
    +Set~String~ contextKeys
  }
  class LegalDocument {
    <<AggregateRoot>>
    +LegalDocumentKind kind
  }
  class GuidedTour {
    <<AggregateRoot>>
    +String tourKey
    +String role
    +List~TourStep~ steps
  }
  class HelpFeedback {
    <<AggregateRoot>>
    +HelpTopicId helpTopicId
    +UserAccountId userAccountId
    +bool helpful
    +String comment
  }
  class DashboardRelevancePolicy {
    <<DomainService>>
    +select(AudienceProfile profile, List~Article~ articles) List~Article~
  }
  Article "*" --> "1..*" Category
  Article "*" --> "0..*" Tag
  HelpTopic <|-- LegalDocument
  HelpFeedback --> HelpTopic
  DashboardRelevancePolicy ..> Article
```

## 4. Commands, events and policies

**Commands and the events they produce (owned events).**

| ID | Domain event | Command | Actor / trigger | Aggregate | Integration event? Consumers | SRS | Pivotal |
|---|---|---|---|---|---|---|---|
| EV-009 | Article Published | Publish Article | MoL/PEF Administrator | Article | N | FR-161, FR-162, FR-163, FR-164, FR-165 | N |
| EV-010 | Article Archived | Archive Article | MoL/PEF Administrator | Article | N | FR-166 | N |
| EV-011 | Help Content Updated | Update Help Content | MoL/PEF Administrator | HelpTopic / FaqEntry | N | FR-167, FR-168, FR-171, FR-174 | N |
| EV-020 | Guided Tour Offered | Offer Guided Tour | Policy PO-04 | GuidedTour | N | FR-173 | N |
| EV-113 | Help Feedback Submitted | Rate Help Content | Any signed-in user | HelpFeedback | N | FR-172 | N |

Basis noted in the Event Storming for these events:

- EV-010 Article Archived: SRS + assumption: FR-166 requires an archive; the explicit archive action is inferred.
- EV-020 Guided Tour Offered: Assumption: the tour is offered when a new account is activated; FR-173 says only 'for new users'.

**Events consumed from other contexts.**

| ID | Event consumed | Published by | Reaction in this context |
|---|---|---|---|
| EV-017 | Job Seeker Account Activated | Identity & Access | PO-04: Whenever a new account is activated, then offer the guided tour. |
| EV-042 | Employer Account Activated | Identity & Access | PO-04: Whenever a new account is activated, then offer the guided tour. |

**Policies owned by this context.**

| ID | Policy | Triggered by | Command issued | Resulting events | Basis |
|---|---|---|---|---|---|
| PO-04 | Whenever a new account is activated, then offer the guided tour. | EV-017 Job Seeker Account Activated; EV-042 Employer Account Activated | Offer Guided Tour | EV-020 Guided Tour Offered | Assumption: trigger inferred from 'for new users'. |
| PO-50 | Whenever an article is published, then show it on the dashboards of users whose profile it is relevant to. | EV-009 Article Published | Show Article on Dashboards | (no new event; updates a read model or state) | SRS |

**End-to-end flows this context takes part in.**

This context takes no step in the twelve Event Storming flows.

## 5. API design

**Content editing** (US-162, US-163, US-164, US-171, US-174) happens in the **adopted CMS admin UI**, with the `Administrator` content-editor permission. Publishing, archiving and editing reach the platform as webhooks: `POST /api/v1/content/cms-webhooks`, signed, role `System`.

**Read and interaction REST endpoints.** Base path `/api/v1/content`. Each endpoint below is a separate list item.

- **`GET /articles`**
  - Request: `category`, `tag`, `q`, `archived`, `cursor`, `Accept-Language`.
  - Response: `[{ slug, title, summary, categories, tags, publishedAt, imageUrl }]`.
  - Role: `Guest`, any.
  - Stories: US-162, US-164, US-166.
- **`GET /articles/{slug}`**
  - Response: the article, with rich content and media.
  - Role: `Guest`, any.
  - Story: US-163.
- **`GET /dashboard-news`**
  - Response: up to 10 relevant articles.
  - Role: any signed-in user.
  - Story: US-165.
- **`GET /help/topics`**
  - Request: `role`, `topic`.
  - Response: help topics and FAQs, grouped.
  - Role: `Guest`, any.
  - Story: US-167.
- **`GET /help/legal-library`**
  - Request: `kind` (law, regulation, contract type).
  - Response: the legal documents.
  - Role: `Guest`, any.
  - Story: US-168.
- **`GET /help/search?q=`**
  - Response: matching topics, FAQs and documents, in both languages.
  - Role: `Guest`, any.
  - Story: US-169.
- **`GET /help/context/{pageKey}`**
  - Response: the help topic for the page and the caller's role.
  - Role: `Guest`, any.
  - Story: US-170.
- **`POST /help/{helpTopicId}/feedback`**
  - Request: `{ helpful, comment? }`.
  - Response: `204`.
  - Role: any signed-in user.
  - Story: US-172.
- **`GET /guided-tours/pending`**
  - Response: the tours offered to the caller.
  - Role: any signed-in user.
  - Story: US-173.
- **`POST /guided-tours/{tourKey}/progress`**
  - Request: `{ status: Completed / Dismissed / Restarted }`.
  - Response: `204`.
  - Role: any signed-in user.
  - Story: US-173.
- **`GET /help/feedback-summary`**
  - Response: helpfulness per topic.
  - Role: `Administrator`.
  - Story: US-172.

**Integration events published.**

This context publishes no integration events (no other context reacts to its events).

**Integration events consumed.**

| Event | Message type | Publisher | Payload fields (defined in the publisher design) |
|---|---|---|---|
| EV-017 Job Seeker Account Activated | `identity-access.JobSeekerAccountActivated.v1` | Identity & Access | `userAccountId`, `jobSeekerId`, `activatedAt` |
| EV-042 Employer Account Activated | `identity-access.EmployerAccountActivated.v1` | Identity & Access | `userAccountId`, `employerId`, `activatedAt` |

## 6. Data model

**CMS store (adopted).** Strapi's database and media library hold articles, categories, tags, FAQs, help topics, legal documents and tour definitions. They are owned by this context and edited only through the CMS.

**Module schema `content_help_center`:**

| Table | Key fields | Notes |
|---|---|---|
| `tour_progress` | (`user_account_id`, `tour_key`) PK, `status`, `offered_at`, `updated_at` | |
| `help_feedback` | (`help_topic_id`, `user_account_id`) PK, `helpful`, `comment`, `submitted_at` | |
| `dashboard_feed` | `audience_key`, `article_id`, `rank`, `published_at` | The PO-50 projection per audience segment, not per user. |
| `inbox_message` | standard | |

**OpenSearch index `content`:** one document per published item and language. Archived items are kept with `archived = true`.

## 7. Integration

| This context is | Counterpart | Pattern | Source | What flows | Implementation |
|---|---|---|---|---|---|
| Downstream (consumer) | Identity & Access | Open Host Service / Conformist | Context Map #16 | Authenticated user, roles and permissions. Events: EV-017 Job Seeker Account Activated, EV-042 Employer Account Activated | EV-017 and EV-042 trigger PO-04, which offers the role's guided tour to the new user. Roles from the token drive help-by-role (FR-168) and dashboard relevance. |

**Other reads, not in the Context Map.** Dashboard relevance (FR-165) needs the user's sectors and location. They are read through `AudienceProfilePort` from Job Seeker Profile and Employer Account & Company Profile at request time, then cached per audience segment. Profile data is never copied into the CMS.

## 8. Non-functional concerns

| Concern | SRS | How this context meets it |
|---|---|---|
| Arabic and English, RTL | NFR-85 to NFR-87, NFR-89 | Every entry has Arabic and English variants. RTL rendering. Translation status is visible to editors. |
| Accessibility | NFR-78, NFR-82, NFR-84 | Alt text is required on images. Captions and transcripts on videos. No autoplay; users can pause any moving content. |
| Performance and SEO | NFR-01, NFR-15, SRS 4.1 | Public content is cached at the edge and server-rendered, with structured data for articles. |
| Culture and politics | NFR-155, NFR-159, NFR-161 | Editorial review in the CMS workflow (draft, then publish). Neutral terminology guidelines for editors. |
| Intellectual property | NFR-123, NFR-125 | Media library entries record source and licence. Attribution is shown where required. |
| Feedback | NFR-95, FR-172 | Helpfulness votes are summarised for content owners. |

## 9. Build, buy or adopt

**Adopt Strapi** (open-source, self-hosted headless CMS). It covers rich content, media, categories and tags, Arabic and English entries, editor roles and draft and publish (FR-161 to FR-164, FR-167, FR-171, FR-174).

- Any headless CMS with the same features works behind `CmsContentPort`.
- **Adopt** OpenSearch, which is already in the stack, for the bilingual search (FR-166, FR-169).
- **Adopt** an open-source front-end library for guided tours (FR-173).

**Keep in-house** (thin):

- webhook-to-event bridging;
- dashboard relevance (PO-50);
- context-help resolution;
- tour progress (PO-04);
- help feedback storage.

## 10. Open questions

**Event Storming hotspots affecting this context.**

The Event Storming raised no hotspot against this context.

**New questions from this design.**

1. **Editors.** Who are the content editors and publishers (MoL, PEF, both)? Is a second-person approval needed before publishing?
2. **Legal library.** Who keeps the laws and regulations library current, and must each document link to an official source?
3. **Notifying users.** Should important announcements also go through Notification (for example a maintenance notice, NFR-53)? That would add one integration event.
