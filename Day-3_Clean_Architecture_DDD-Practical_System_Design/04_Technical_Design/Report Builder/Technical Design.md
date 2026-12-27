# Technical Design: Report Builder

| Field | Value |
|---|---|
| Bounded Context | Report Builder |
| Domain | Reporting & BI Tooling (Generic) |
| SRS | section 3.5.4; FR-135 to FR-142 |
| Key aggregates / entities (Context Map) | ReportTemplate, SavedReport, ReportSchedule, ReportExport |
| User stories | 8 (0 Must = SRS SHALL, Phase 1; 8 Should = SRS SHOULD, Phase 2) |
| Domain events owned | 7 (1 integration events) |
| Events consumed from other contexts | 1 |
| Module / message prefix | `report-builder` |

_Sources: Annex A SRS (Sections 3 to 6), `01_Context_Map/Bounded Contexts.md`, `03_Event_Storming/Event Storming.xlsx`, `02_User_Stories/Report Builder/`. Conventions shared by every context are in [the Technical Design README](../README.md). Anything not stated in those sources is marked **Assumption**._

## 1. Purpose and scope

**Responsibility.** Report Builder is the generic reporting toolkit. It covers:

- a flexible reporting framework integrated with Microsoft Power BI (FR-135);
- report templates with configurable parameters (FR-136);
- tables, charts and visualisations (FR-137);
- scheduled recurring reports with automated distribution (FR-138);
- export to PDF, Excel and CSV (FR-139);
- a report builder interface (FR-140) and a saved report library (FR-141);
- role-based report access (FR-142).

**Domain and type.** It belongs to Reporting & BI Tooling, a **Generic** domain.

- The insight belongs to Labour Market Intelligence; this context only presents and distributes it (Context Map).
- **Adopt Power BI**, which the SRS names, and keep a thin module for the template catalogue, the library, schedules, access rules and dataset publishing.
- All its FRs are SHOULD, so this is **Phase 2**. Phase 1 covers FR-46 downloads in Labour Market Analytics.

**In scope (user stories).**

| ID | Story | Actor | Priority | SRS |
|---|---|---|---|---|
| [US-138](../../02_User_Stories/Report%20Builder/US-138%20Power%20BI%20Reporting%20Integration.md) | Power BI Reporting Integration | MoL / PEF Administrator | Should | FR-135 |
| [US-139](../../02_User_Stories/Report%20Builder/US-139%20Report%20Templates%20with%20Parameters.md) | Report Templates with Parameters | MoL / PEF Administrator | Should | FR-136 |
| [US-140](../../02_User_Stories/Report%20Builder/US-140%20Reports%20as%20Tables%2C%20Charts%20and%20Visualisations.md) | Reports as Tables, Charts and Visualisations | Government Official | Should | FR-137 |
| [US-141](../../02_User_Stories/Report%20Builder/US-141%20Schedule%20Recurring%20Reports%20with%20Automated%20Distribution.md) | Schedule Recurring Reports with Automated Distribution | MoL / PEF Administrator | Should | FR-138 |
| [US-142](../../02_User_Stories/Report%20Builder/US-142%20Export%20Reports%20as%20PDF%2C%20Excel%20or%20CSV.md) | Export Reports as PDF, Excel or CSV | Government Official | Should | FR-139 |
| [US-143](../../02_User_Stories/Report%20Builder/US-143%20Report%20Builder%20Interface.md) | Report Builder Interface | Government Official | Should | FR-140 |
| [US-144](../../02_User_Stories/Report%20Builder/US-144%20Saved%20Report%20Library.md) | Saved Report Library | Government Official | Should | FR-141 |
| [US-145](../../02_User_Stories/Report%20Builder/US-145%20Role-Based%20Report%20Access.md) | Role-Based Report Access | MoL / PEF Administrator | Should | FR-142 |

**Out of scope.**
- *Computing metrics.* That is Labour Market Analytics.
- *Technical dashboards.* That is System Performance Monitoring.
- *Delivering the email.* That is Notification, from EV-135.

## 2. Clean Architecture layers

```mermaid
flowchart TB
  subgraph InterfaceLayer["Interface layer"]
    InterfaceItems["ReportTemplateController (REST)<br/>ReportBuildController (REST)<br/>ReportLibraryController (REST)<br/>ReportScheduleController (REST)<br/>ReportExportController (REST)<br/>PowerBiDatasetController (REST and embed tokens)<br/>ReportScheduler<br/>LabourMarketReportConsumer"]
  end
  subgraph ApplicationLayer["Application layer"]
    ApplicationItems["DefineReportTemplateHandler<br/>BuildCustomReportHandler<br/>SaveReportToLibraryHandler<br/>ScheduleRecurringReportHandler<br/>DistributeScheduledReportHandler<br/>ExportReportHandler<br/>PublishDatasetToPowerBiHandler<br/>ConfigureReportAccessHandler<br/>AddPeriodicReportToLibraryHandler<br/>Query handlers<br/>Ports: ReportingEnginePort, DatasetSourcePort, ReportFileStoragePort, EventPublisher"]
  end
  subgraph DomainLayer["Domain layer"]
    DomainItems["ReportTemplate<br/>SavedReport<br/>ReportSchedule<br/>ReportExport<br/>ReportAccessRule<br/>ReportParameter<br/>Repository interfaces"]
  end
  subgraph InfrastructureLayer["Infrastructure layer"]
    InfrastructureItems["Microsoft Power BI (service, or Report Server on-premises): datasets, paginated reports, embedding, export API<br/>Labour Market Analytics reporting replica (dataset source)<br/>Object storage for exported files<br/>PostgreSQL<br/>Outbox and inbox<br/>Scheduler lock"]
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
| Aggregate | `ReportTemplate` | Name (bilingual), dataset, parameters (`ReportParameter`: name, type, allowed values, default), visual layout (table, chart kinds; FR-137), the reporting-engine report ID, and the roles allowed (FR-142). |
| Aggregate | `SavedReport` | A built report (a template plus parameter values), saved by a user in the library (FR-141), with owner, sharing (private, or role-shared) and last run. Periodic labour market reports also appear here (EV-129). |
| Aggregate | `ReportSchedule` | Recurrence (cron), recipients (users or distribution groups), format, time zone (Palestine), active flag (FR-138). |
| Aggregate | `ReportExport` | One produced file: format (PDF, Excel, CSV), file reference, size, produced at, expiry. Power BI dataset publication is recorded on the dataset entry. |
| Value object | `ReportAccessRule` | Role → templates and datasets, plus a row-level filter (for example a governorate for a regional official) (FR-142). |
| Domain events | EV-131 to EV-137 | |
| Repository interfaces | `ReportTemplateRepository`, `SavedReportRepository`, `ReportScheduleRepository`, `ReportExportRepository` | |

### Application layer

| Use case (handler) | Kind | Event Storming command | Stories | Emits |
|---|---|---|---|---|
| `DefineReportTemplateHandler` | Command | Define Report Template | US-139, US-140 | EV-131 Report Template Defined |
| `BuildCustomReportHandler` | Command (in the report builder) | Build Custom Report | US-140, US-143 | EV-132 Custom Report Built |
| `SaveReportToLibraryHandler` | Command | Save Report to Library | US-144 | EV-133 Report Saved to Library |
| `ScheduleRecurringReportHandler` | Command | Schedule Recurring Report | US-141 | EV-134 Recurring Report Scheduled |
| `DistributeScheduledReportHandler` | Command (from PO-42, scheduler) | Distribute Scheduled Report | US-141 | EV-135 Scheduled Report Distributed |
| `ExportReportHandler` | Command | Export Report (PDF, Excel, CSV) | US-142 | EV-136 Report Exported |
| `PublishDatasetToPowerBiHandler` | Command (Power BI refresh pulls the published dataset) | Publish Dataset to Power BI | US-138 | EV-137 Report Dataset Published to Power BI |
| `ConfigureReportAccessHandler` | Command (**Assumption**: administration of FR-142) | - | US-145 | none |
| `AddPeriodicReportToLibraryHandler` | Event reaction (EV-129) | - | US-144 | none |
| `ListTemplatesQueryHandler`, `ListLibraryQueryHandler`, `GetEmbedTokenQueryHandler` | Queries (filtered by role) | - | US-145, US-138 | - |

**Ports (driven).**

| Port | Purpose | Adapter |
|---|---|---|
| `ReportingEnginePort` | Renders a template with parameters, exports to PDF, Excel or CSV, embeds interactive reports, and refreshes datasets | Power BI REST API (service) or Report Server API |
| `DatasetSourcePort` | Curated datasets and their schemas | Labour Market Analytics dataset API and reporting replica |
| `ReportFileStoragePort` | Stores exported files with expiring, signed download links | Object storage |
| `EventPublisher` | Integration events | Outbox |

### Infrastructure layer

**Microsoft Power BI** does the reporting work:

- Interactive reports and the authoring experience: Power BI Desktop or the web for analysts with permission (FR-140).
- Paginated reports for parameterised templates and pixel-perfect PDF and Excel exports (FR-136, FR-139).
- Row-level security roles mapped from the platform's roles (FR-142).
- If hosting is on-premises, Power BI Report Server.

**Gateway to Power BI.** A Power BI on-premises data gateway, or a direct connection, reads the **reporting replica** of Labour Market Analytics. It never reads the transactional schemas.

**Module store.** PostgreSQL schema `report_builder`.

### Interface layer

- REST under `/api/v1/reports`.
- The report scheduler (PO-42).
- A consumer for EV-129.
- Embedded Power BI views in the admin and government portal.

## 3. Domain model

**Aggregates and invariants.**

- **Access**
  - A user can build, view, export or schedule only templates and datasets that their role allows (FR-142).
  - Row-level filters are always applied, including in scheduled and exported reports.
- **`ReportTemplate`**
  - Parameters must be valid for the dataset's fields. Defaults must be within the allowed values.
- **`ReportSchedule`**
  - Every recipient must be allowed to see the report. A recipient whose role changes is dropped at the next run, and the schedule owner is told.
- **`ReportExport`**
  - Exported files expire. **Assumption**: after 30 days.
  - Download links are signed and single-user.
- **Datasets**
  - Only published, disclosure-controlled datasets (from Labour Market Analytics) can be used. There is no raw table access.

```mermaid
classDiagram
  class ReportTemplate {
    <<AggregateRoot>>
    +ReportTemplateId id
    +LocalizedText name
    +DatasetId dataset
    +List~ReportParameter~ parameters
    +List~VisualKind~ visuals
    +String engineReportId
    +Set~String~ allowedRoles
  }
  class ReportParameter {
    <<ValueObject>>
    +String name
    +ParameterType type
    +List~String~ allowedValues
    +String defaultValue
  }
  class SavedReport {
    <<AggregateRoot>>
    +SavedReportId id
    +ReportTemplateId templateId
    +Map~String, String~ parameterValues
    +UserAccountId owner
    +Sharing sharing
    +Instant lastRunAt
  }
  class ReportSchedule {
    <<AggregateRoot>>
    +ReportScheduleId id
    +SavedReportId savedReportId
    +String cron
    +List~Recipient~ recipients
    +ExportFormat format
    +bool active
    +dueAt(Instant now) bool
  }
  class ReportExport {
    <<AggregateRoot>>
    +ReportExportId id
    +SavedReportId savedReportId
    +ExportFormat format
    +String fileReference
    +Instant producedAt
    +Instant expiresAt
  }
  class ReportAccessRule {
    <<ValueObject>>
    +String role
    +Set~ReportTemplateId~ templates
    +String rowFilter
  }
  ReportTemplate *-- "0..*" ReportParameter
  SavedReport --> ReportTemplate
  ReportSchedule --> SavedReport
  ReportExport --> SavedReport
  ReportAccessRule ..> ReportTemplate : governs
```

## 4. Commands, events and policies

**Commands and the events they produce (owned events).**

| ID | Domain event | Command | Actor / trigger | Aggregate | Integration event? Consumers | SRS | Pivotal |
|---|---|---|---|---|---|---|---|
| EV-131 | Report Template Defined | Define Report Template | MoL/PEF Administrator | ReportTemplate | N | FR-136, FR-137 | N |
| EV-132 | Custom Report Built | Build Custom Report | Government Official / Analyst | SavedReport | N | FR-140, FR-142, FR-137 | N |
| EV-133 | Report Saved to Library | Save Report to Library | Government Official / Analyst | SavedReport | N | FR-141 | N |
| EV-134 | Recurring Report Scheduled | Schedule Recurring Report | MoL/PEF Administrator | ReportSchedule | N | FR-138 | N |
| EV-135 | Scheduled Report Distributed | Distribute Scheduled Report | Time (scheduler) | ReportSchedule | Y: Notification | FR-138 | N |
| EV-136 | Report Exported | Export Report (PDF, Excel, CSV) | Government Official / Analyst | ReportExport | N | FR-139 | N |
| EV-137 | Report Dataset Published to Power BI | Publish Dataset to Power BI | Microsoft Power BI | ReportExport | N | FR-135 | N |

Basis noted in the Event Storming for these events:

- EV-137 Report Dataset Published to Power BI: SRS + assumption: Power BI pulls a published dataset.

**Events consumed from other contexts.**

| ID | Event consumed | Published by | Reaction in this context |
|---|---|---|---|
| EV-129 | Periodic Labour Market Report Generated | Labour Market Analytics | `AddPeriodicReportToLibraryHandler` adds the generated periodic labour market report to the library as a role-shared `SavedReport` for government stakeholders, with its files (FR-127, FR-141). |

**Policies owned by this context.**

| ID | Policy | Triggered by | Command issued | Resulting events | Basis |
|---|---|---|---|---|---|
| PO-42 | Whenever a recurring report falls due, then generate it and distribute it to its recipients. | Time: report schedule; EV-134 Recurring Report Scheduled | Distribute Scheduled Report | EV-135 Scheduled Report Distributed | SRS |

**End-to-end flows this context takes part in.**

- **FL-09 Activity to labour market report**: steps 5 (Recurring Report Scheduled), 6 (Scheduled Report Distributed), 8 (Report Dataset Published to Power BI).

## 5. API design

**REST endpoints.** Base path `/api/v1/reports`. Each endpoint below is a separate list item.

- **`GET /templates`**
  - Response: the templates the caller may use, with their parameters.
  - Role: `GovernmentOfficial`; `Administrator`.
  - Stories: US-139, US-145.
- **`POST /templates`**
  - Request: `{ name{ar,en}, datasetId, parameters[], visuals[], engineReportId, allowedRoles[] }`.
  - Response: `201`.
  - Role: `Administrator`.
  - Story: US-139.
- **`POST /builds`**
  - Request: `{ templateId, parameterValues{}, visuals[] }`.
  - Response: `200 { buildId, embedUrl, embedToken }`.
  - Role: `GovernmentOfficial`; `Administrator` (with the report-builder permission).
  - Stories: US-140, US-143.
- **`GET /library`**
  - Response: the saved and shared reports visible to the caller.
  - Role: `GovernmentOfficial`; `Administrator`.
  - Story: US-144.
- **`POST /library`**
  - Request: `{ buildId, name, sharing }`.
  - Response: `201 { savedReportId }`.
  - Role: `GovernmentOfficial`; `Administrator`.
  - Story: US-144.
- **`POST /library/{savedReportId}/exports`**
  - Request: `{ format: PDF / Excel / CSV }`.
  - Response: `202 { exportId }`, then a download link.
  - Role: as for the library.
  - Story: US-142.
- **`GET /exports/{exportId}/download`**
  - Response: the file (signed link).
  - Role: the requester.
  - Story: US-142.
- **`POST /schedules`**
  - Request: `{ savedReportId, cron, recipients[], format }`.
  - Response: `201`, or `422` if a recipient lacks access.
  - Role: `Administrator`.
  - Story: US-141.
- **`GET /schedules`**, **`PATCH /schedules/{scheduleId}`**, **`DELETE /schedules/{scheduleId}`**
  - Manage existing schedules.
  - Role: `Administrator`.
  - Story: US-141.
- **`GET /datasets`**
  - Response: the published datasets with refresh status.
  - Role: `Administrator`.
  - Story: US-138.
- **`POST /datasets/{datasetId}/publish`**
  - Response: `202`. The Power BI refresh is triggered, and EV-137 is recorded when the refresh completes.
  - Role: `Administrator`.
  - Story: US-138.
- **`GET /access-rules`** and **`PUT /access-rules/{role}`**
  - Request (PUT): `{ templates[], datasets[], rowFilter }`.
  - Response: `200`.
  - Role: `Administrator`.
  - Story: US-145.

**Integration events published.**

| Event | Message type | Consumers | Payload (`data`) fields |
|---|---|---|---|
| EV-135 Scheduled Report Distributed | `report-builder.ScheduledReportDistributed.v1` | Notification | `reportScheduleId`, `savedReportId`, `runId`, `title{ar,en}`, `recipientUserAccountIds[]`, `format`, `exportId` (recipients download through a signed link, not an attachment), `distributedAt` |

**Integration events consumed.**

| Event | Message type | Publisher | Payload fields (defined in the publisher design) |
|---|---|---|---|
| EV-129 Periodic Labour Market Report Generated | `labour-market-analytics.PeriodicLabourMarketReportGenerated.v1` | Labour Market Analytics | `reportId`, `period`, `reportType` (Monthly / Quarterly / Annual), `title{ar,en}`, `audience` (GovernmentStakeholders), `formats[]`, `generatedAt` |

## 6. Data model

**Power BI (adopted).** Datasets, reports, row-level security roles and the workspace. It is configured by this module.

**Module schema `report_builder`:**

| Table | Key fields | Notes |
|---|---|---|
| `report_template` | `id`, `name` (json), `dataset_id`, `parameters` (json), `visuals[]`, `engine_report_id`, `allowed_roles[]`, `version` | |
| `saved_report` | `id`, `template_id`, `parameter_values` (json), `owner_user_account_id`, `sharing`, `source` (UserBuilt / PeriodicLabourMarketReport), `last_run_at` | |
| `report_schedule` | `id`, `saved_report_id`, `cron`, `time_zone`, `recipients` (json), `format`, `active`, `next_run_at` | |
| `report_run` | `id`, `report_schedule_id`, `started_at`, `finished_at`, `status`, `export_id?` | |
| `report_export` | `id`, `saved_report_id`, `format`, `object_key`, `size_bytes`, `requested_by`, `produced_at`, `expires_at` | |
| `report_access_rule` | `role` (PK), `template_ids[]`, `dataset_ids[]`, `row_filter` | |
| `dataset_publication` | `dataset_id`, `refreshed_at`, `status` | Source of EV-137. |
| `outbox_message`, `inbox_message` | standard | |

## 7. Integration

| This context is | Counterpart | Pattern | Source | What flows | Implementation |
|---|---|---|---|---|---|
| Downstream (consumer) | Identity & Access | Open Host Service / Conformist | Context Map #16 | Authenticated user, roles and permissions | Roles and permissions from tokens drive `ReportAccessRule` (FR-142). The Power BI row-level security roles are synchronised from them. |
| Downstream (consumer) | Labour Market Analytics | Customer / Supplier | Context Map #20 | Metrics and datasets for templates, schedules and Power BI. Events: EV-129 Periodic Labour Market Report Generated | Customer / Supplier, with this context as the customer. Labour Market Analytics publishes curated, disclosure-controlled datasets on its reporting replica, and Report Builder builds templates and Power BI datasets on them. EV-129 adds each periodic labour market report to the library. Report Builder never computes labour market figures itself. |
| Upstream (supplier) | Notification | Domain events -> Open Host Service | Context Map #21 | Events: EV-135 Scheduled Report Distributed | EV-135 Scheduled Report Distributed triggers PO-16, which emails each recipient a signed download link in their language. |

## 8. Non-functional concerns

| Concern | SRS | How this context meets it |
|---|---|---|
| Access control | FR-142, NFR-24 | Role-based template and dataset access, plus row-level filters, enforced in the module and in Power BI. Every export is recorded (EV-136). |
| Privacy | NFR-36, NFR-39 | Only disclosure-controlled, aggregated datasets. No personal data in reports. Exported files expire. |
| Performance | NFR-11 | Reports read the reporting replica, never the transactional databases. Heavy schedules run off-peak (NFR-52). |
| Formats | FR-139, NFR-116 | PDF, Excel and CSV. |
| Arabic and English | NFR-85, NFR-88 | Bilingual template names and labels. RTL-capable report layouts. Locale number and date formats. |
| Availability | NFR-55 | A reporting engine outage only delays exports and schedules; they retry. Labour Market Analytics' own downloads (FR-46) still work. |

## 9. Build, buy or adopt

**Adopt Microsoft Power BI**, which FR-135 names: report authoring and builder (FR-140), visuals (FR-137), paginated templates with parameters (FR-136), export (FR-139) and row-level security (FR-142). Licensing depends on hosting:

- Power BI Report Server for on-premises;
- Power BI Pro, Premium or Embedded in the cloud.

**Keep in-house** (thin):

- the template and library catalogue (so the platform UI lists reports by role);
- schedules and distribution through Notification (recipients without Power BI licences get a file link);
- the access-rule mapping;
- dataset publication tracking.

Licensing is an SRS dependency (SRS 2.7 Dependency 5, procurement).

## 10. Open questions

**Event Storming hotspots affecting this context.**

The Event Storming raised no hotspot against this context.

**New questions from this design.**

1. **Licences.** Which Power BI edition and licences will MoL procure? On-premises Report Server and the cloud service differ in export and subscription features.
2. **Audience.** Who outside MoL and PEF (other ministries, donors such as Enabel) may receive reports, and with which row-level restrictions?
3. **Export retention.** How long must exported report files be kept?
