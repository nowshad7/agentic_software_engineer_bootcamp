# Technical Design: System Performance Monitoring

| Field | Value |
|---|---|
| Bounded Context | System Performance Monitoring |
| Domain | Platform Monitoring (Generic) |
| SRS | section 3.5.3; FR-128 to FR-134 |
| Key aggregates / entities (Context Map) | PerformanceMetric, HealthDashboard, Alert, MetricHistory |
| User stories | 6 (0 Must = SRS SHALL, Phase 1; 6 Should = SRS SHOULD, Phase 2) |
| Domain events owned | 5 (1 integration events) |
| Events consumed from other contexts | 1 |
| Module / message prefix | `performance-monitoring` |

_Sources: Annex A SRS (Sections 3 to 6), `01_Context_Map/Bounded Contexts.md`, `03_Event_Storming/Event Storming.xlsx`, `02_User_Stories/System Performance Monitoring/`. Conventions shared by every context are in [the Technical Design README](../README.md). Anything not stated in those sources is marked **Assumption**._

## 1. Purpose and scope

**Responsibility.** System Performance Monitoring watches how the platform performs. It covers:

- system performance metrics (FR-128);
- matching algorithm performance: accuracy, precision, recall, satisfaction (FR-129);
- usage patterns: peak times, popular features, engagement (FR-130);
- technical metrics: response times, resource use, error rates (FR-131);
- administrator health dashboards (FR-132);
- alerts on issues and anomalies (FR-133);
- history for trends and capacity planning (FR-134).

It is also the operational home for NFR-130 (SLA tracking) and NFR-132 to NFR-137 (logging and monitoring).

**Domain and type.** It belongs to Platform Monitoring, a **Generic** domain. **Adopt observability tooling** (Context Map).

- The only domain-specific part is matching quality, fed by Matching's EV-087 (Context Map #24).
- All its FRs are SHOULD, so the dashboards are **Phase 2**. The telemetry itself (logs, metrics, health checks) is needed from Phase 1 to meet NFR-132 to NFR-134.

**In scope (user stories).**

| ID | Story | Actor | Priority | SRS |
|---|---|---|---|---|
| [US-132](../../02_User_Stories/System%20Performance%20Monitoring/US-132%20Technical%20Performance%20Metrics.md) | Technical Performance Metrics | MoL / PEF Administrator | Should | FR-128, FR-131 |
| [US-133](../../02_User_Stories/System%20Performance%20Monitoring/US-133%20Matching%20Algorithm%20Performance%20Metrics.md) | Matching Algorithm Performance Metrics | MoL / PEF Administrator | Should | FR-129 |
| [US-134](../../02_User_Stories/System%20Performance%20Monitoring/US-134%20System%20Usage%20Patterns.md) | System Usage Patterns | MoL / PEF Administrator | Should | FR-130 |
| [US-135](../../02_User_Stories/System%20Performance%20Monitoring/US-135%20System%20Health%20Dashboard.md) | System Health Dashboard | MoL / PEF Administrator | Should | FR-132 |
| [US-136](../../02_User_Stories/System%20Performance%20Monitoring/US-136%20Performance%20and%20Anomaly%20Alerts.md) | Performance and Anomaly Alerts | MoL / PEF Administrator | Should | FR-133 |
| [US-137](../../02_User_Stories/System%20Performance%20Monitoring/US-137%20Historical%20Performance%20Data%20for%20Capacity%20Planning.md) | Historical Performance Data for Capacity Planning | MoL / PEF Administrator | Should | FR-134 |

**Out of scope.**
- *Business and labour market statistics.* That is Labour Market Analytics.
- *Recording user activity for analytics.* That is Activity Tracking.
- *Security incident response procedures (NFR-47).* That is an operations process. This context supplies the alerts.

## 2. Clean Architecture layers

```mermaid
flowchart TB
  subgraph InterfaceLayer["Interface layer"]
    InterfaceItems["MonitoringController (REST summaries and alert management)<br/>Embedded dashboards (Grafana)<br/>AlertmanagerWebhookReceiver<br/>MatchingEventConsumer<br/>MonitoringSchedulers (usage analysis, history archive)"]
  end
  subgraph ApplicationLayer["Application layer"]
    ApplicationItems["CollectTechnicalMetricsHandler<br/>AnalyseUsagePatternsHandler<br/>MeasureMatchingQualityHandler<br/>RaisePerformanceAlertHandler<br/>AcknowledgeAlertHandler<br/>ConfigureAlertRuleHandler<br/>ArchivePerformanceHistoryHandler<br/>Query handlers<br/>Ports: MetricsStorePort, AlertingPort, LogStorePort, OutcomeLabelPort, EventPublisher"]
  end
  subgraph DomainLayer["Domain layer"]
    DomainItems["PerformanceMetric<br/>HealthDashboard<br/>Alert<br/>AlertRule<br/>MetricHistory<br/>MatchingQualityCalculator<br/>Repository interfaces"]
  end
  subgraph InfrastructureLayer["Infrastructure layer"]
    InfrastructureItems["OpenTelemetry SDKs and Collector<br/>Prometheus and a long-term metric store<br/>Loki (logs)<br/>Tempo (traces)<br/>Grafana (dashboards)<br/>Alertmanager<br/>Front-end real-user monitoring (consented)<br/>PostgreSQL (alerts, rules, matching quality)<br/>Outbox and inbox"]
  end
  InterfaceLayer -->|calls use cases| ApplicationLayer
  ApplicationLayer -->|loads and saves aggregates, raises events| DomainLayer
  InfrastructureLayer -.->|implements repository and port interfaces| DomainLayer
  InfrastructureLayer -.->|implements application ports| ApplicationLayer
```

Dependencies point inwards only: the Domain layer depends on nothing; Application depends on Domain; Interface and Infrastructure depend on Application and Domain abstractions, never the reverse.

### Domain layer

Raw telemetry lives in the adopted tools. The module models what administrators decide on: the metric catalogue, alerts and rules, and matching quality.

| Building block | Name | Notes |
|---|---|---|
| Aggregate | `PerformanceMetric` | A catalogued metric: name, kind (Technical, Usage, MatchingQuality), unit, source query, SLA target (for example p95 page time < 3 s, NFR-01). Its values are time series in the metrics store. |
| Aggregate | `HealthDashboard` | A dashboard definition: panels, audience role and links. It is provisioned into the dashboard tool (FR-132). |
| Aggregate | `Alert` | A raised alert: rule, severity (Info, Warning, Critical), metric value, threshold, started, acknowledged by, resolved (FR-133). |
| Entity | `AlertRule` | Metric, condition, duration, severity, recipients group. It is configurable by administrators, without code (NFR-103). |
| Aggregate | `MetricHistory` | Archive policy: raw resolution kept for N days, downsampled for M years (FR-134). |
| Domain service | `MatchingQualityCalculator` | From EV-087 run data: throughput, latency, scores per run and score distribution. Once outcome labels exist (hires, user feedback): precision, recall and accuracy (HS-22, HS-01). |
| Domain events | EV-138 to EV-142 | |
| Repository interfaces | `PerformanceMetricRepository`, `AlertRepository`, `AlertRuleRepository`, `MatchingQualityRepository` | |

### Application layer

| Use case (handler) | Kind | Event Storming command | Stories | Emits |
|---|---|---|---|---|
| `CollectTechnicalMetricsHandler` | Command (scheduler: a periodic snapshot of SLA metrics; raw scraping is continuous in the adopted tools) | Collect Technical Metrics | US-132, US-135 | EV-138 Performance Metrics Collected |
| `AnalyseUsagePatternsHandler` | Command (scheduler, daily) | Analyse Usage Patterns | US-134 | EV-139 Usage Patterns Analysed |
| `MeasureMatchingQualityHandler` | Command (from PO-53) | Measure Matching Quality | US-133 | EV-140 Matching Performance Measured |
| `RaisePerformanceAlertHandler` | Command (from PO-43; also an Alertmanager webhook) | Raise Performance Alert | US-136 | EV-141 Performance Alert Raised |
| `AcknowledgeAlertHandler`, `ConfigureAlertRuleHandler` | Command (**Assumption**) | - | US-136 | none |
| `ArchivePerformanceHistoryHandler` | Command (scheduler) | Archive Performance History | US-137 | EV-142 Performance History Archived |
| `GetHealthSummaryQueryHandler`, `GetTechnicalMetricsQueryHandler`, `GetMatchingQualityQueryHandler`, `GetUsagePatternsQueryHandler`, `GetHistoryQueryHandler` | Queries | - | US-132 to US-137 | - |

**Ports (driven).**

| Port | Purpose | Adapter |
|---|---|---|
| `MetricsStorePort` | Queries time series; writes the matching-quality series | Prometheus and the long-term store |
| `AlertingPort` | Synchronises alert rules; receives fired alerts | Alertmanager and Prometheus rule files |
| `LogStorePort` | Error-rate and log-pattern queries | Loki |
| `OutcomeLabelPort` | Future source of ground truth for matching precision and recall | A Job Application context or outcome data (HS-01, HS-22); not available yet |
| `EventPublisher` | Integration events | Outbox |

### Infrastructure layer

**Telemetry.** Every deployable is instrumented with **OpenTelemetry**: traces, metrics and logs carrying the `correlationid`. The OpenTelemetry Collector routes them:

- metrics → Prometheus, then a long-term store;
- logs → Loki;
- traces → Tempo.

**Dashboards and alerts.** **Grafana** shows the dashboards, provisioned as code from `HealthDashboard` definitions. **Alertmanager** routes alerts to the module's webhook, which raises the domain `Alert` and EV-141.

**Health and usage signals.**

- Every module exposes `/health/live` and `/health/ready` (NFR-148).
- Synthetic checks probe key user journeys: search, sign-in, posting (NFR-133).
- Usage patterns (FR-130) come from gateway request metrics plus consented, anonymous front-end telemetry (feature and page counters).

**Module store.** PostgreSQL schema `performance_monitoring`.

### Interface layer

- REST under `/api/v1/monitoring`.
- Grafana dashboards embedded in the admin console, with single sign-on through Identity & Access.
- The Alertmanager webhook.
- A consumer for EV-087.

## 3. Domain model

**Aggregates and invariants.**

- **`AlertRule`**
  - Must reference a catalogued metric and have a duration, so that a single spike does not page anyone.
  - Severity Critical requires an on-duty recipient group.
- **`Alert`**
  - At most one open alert per rule. Repeats update the open one.
  - Acknowledgement and resolution are recorded with who and when (NFR-130, NFR-131).
- **Matching quality**
  - Precision and recall are reported as "not available" until outcome labels exist. They are never inferred from scores alone (HS-22).
- **`MetricHistory`**
  - Downsampling keeps at least daily resolution for the capacity-planning horizon. **Assumption**: 3 years, matching NFR-21's growth horizon.

```mermaid
classDiagram
  class PerformanceMetric {
    <<AggregateRoot>>
    +String name
    +MetricKind kind
    +String unit
    +String sourceQuery
    +SlaTarget slaTarget
  }
  class HealthDashboard {
    <<AggregateRoot>>
    +String key
    +String audienceRole
    +List~Panel~ panels
  }
  class AlertRule {
    <<Entity>>
    +AlertRuleId id
    +String metricName
    +String condition
    +Duration forDuration
    +Severity severity
    +String recipientsGroup
  }
  class Alert {
    <<AggregateRoot>>
    +AlertId id
    +AlertRuleId ruleId
    +Severity severity
    +decimal observedValue
    +decimal threshold
    +Instant startedAt
    +UserAccountId acknowledgedBy
    +Instant resolvedAt
    +acknowledge(UserAccountId by)
    +resolve(Instant at)
  }
  class MetricHistory {
    <<AggregateRoot>>
    +Duration rawRetention
    +Duration downsampledRetention
    +String downsampleResolution
  }
  class MatchingQualityCalculator {
    <<DomainService>>
    +measure(MatchingRunSummary run) MatchingQuality
  }
  AlertRule --> PerformanceMetric
  Alert --> AlertRule
  HealthDashboard ..> PerformanceMetric : shows
  MatchingQualityCalculator ..> PerformanceMetric : writes series
```

**Initial SLA metric catalogue** (from the SRS):

| Metric | Target | SRS |
|---|---|---|
| Page load time p95 | < 3 s; < 4.5 s at peak (50% degradation) | NFR-01, NFR-05 |
| Search latency p95 | < 2 s | NFR-02 |
| Single match latency p95 | < 5 s | NFR-03 |
| Batch matching duration | ≤ 2 min standard | NFR-04 |
| Concurrent users | 1,000 normal; 5,000 peak | NFR-06, NFR-07 |
| CPU and memory | ≤ 80% normal | NFR-11, NFR-12 |
| Availability | 99.5% working hours; 99.0% otherwise | NFR-50, NFR-51 |
| Error rate, dead-letter queue depth, consumer lag | Thresholds set by administrators | FR-131, NFR-134 |

## 4. Commands, events and policies

**Commands and the events they produce (owned events).**

| ID | Domain event | Command | Actor / trigger | Aggregate | Integration event? Consumers | SRS | Pivotal |
|---|---|---|---|---|---|---|---|
| EV-138 | Performance Metrics Collected | Collect Technical Metrics | Time (scheduler) | PerformanceMetric | N | FR-128, FR-131, FR-132 | N |
| EV-139 | Usage Patterns Analysed | Analyse Usage Patterns | Time (scheduler) | PerformanceMetric | N | FR-130, FR-132 | N |
| EV-140 | Matching Performance Measured | Measure Matching Quality | Policy PO-53 | PerformanceMetric | N | FR-129 | N |
| EV-141 | Performance Alert Raised | Raise Performance Alert | Policy PO-43 | Alert | Y: Notification | FR-133 | N |
| EV-142 | Performance History Archived | Archive Performance History | Time (scheduler) | MetricHistory | N | FR-134 | N |

**Events consumed from other contexts.**

| ID | Event consumed | Published by | Reaction in this context |
|---|---|---|---|
| EV-087 | Match Scores Calculated | Matching | PO-53: Whenever match scores are calculated, then feed matching quality metrics to monitoring. |

**Policies owned by this context.**

| ID | Policy | Triggered by | Command issued | Resulting events | Basis |
|---|---|---|---|---|---|
| PO-43 | Whenever a metric breaches its threshold or an anomaly is detected, then raise an alert to administrators. | EV-138 Performance Metrics Collected; EV-139 Usage Patterns Analysed; EV-140 Matching Performance Measured | Raise Performance Alert | EV-141 Performance Alert Raised | SRS |
| PO-53 | Whenever match scores are calculated, then feed matching quality metrics to monitoring. | EV-087 Match Scores Calculated | Measure Matching Quality | EV-140 Matching Performance Measured | SRS |

**End-to-end flows this context takes part in.**

- **FL-12 Matching quality monitoring**: steps 2 (Matching Performance Measured), 3 (Performance Alert Raised).

## 5. API design

**REST endpoints.** Base path `/api/v1/monitoring`. Each endpoint below is a separate list item.

- **`GET /health`**
  - Response: `{ overall, components: [{ name, status, latencyP95, errorRate }], openAlerts }`.
  - Role: `Administrator`.
  - Story: US-135.
- **`GET /metrics/technical`**
  - Request: `from`, `to`, `component`.
  - Response: response times, resource use and error rates against the SLA targets.
  - Role: `Administrator`.
  - Story: US-132.
- **`GET /metrics/matching`**
  - Request: `from`, `to`.
  - Response: `{ runs, pairsScored, latencyP95, scoreDistribution, precision?, recall?, accuracy?, satisfaction? }`.
  - Role: `Administrator`.
  - Story: US-133.
- **`GET /metrics/usage`**
  - Request: `from`, `to`.
  - Response: `{ peakHours[], popularFeatures[], activeUsers, engagement }`.
  - Role: `Administrator`.
  - Story: US-134.
- **`GET /alerts`**
  - Request: `status`, `severity`.
  - Response: the alerts.
  - Role: `Administrator`.
  - Story: US-136.
- **`POST /alerts/{alertId}/acknowledge`**
  - Response: `200`.
  - Role: `Administrator`.
  - Story: US-136.
- **`GET /alert-rules`**
  - Response: the alert rules.
  - Role: `Administrator`.
  - Story: US-136.
- **`PUT /alert-rules/{alertRuleId}`**
  - Request: `{ condition, forDuration, severity, recipientsGroup }`.
  - Response: `200`; the rule is synchronised to the alerting tool.
  - Role: `Administrator`.
  - Story: US-136.
- **`GET /history`**
  - Request: `metric`, `from`, `to`, `resolution`.
  - Response: the time series for trends and capacity planning.
  - Role: `Administrator`.
  - Story: US-137.
- **`POST /internal/alertmanager-webhook`**
  - Request: the Alertmanager payload.
  - Response: `204`.
  - Role: `System` (signed).
  - Story: US-136.

**Integration events published.**

| Event | Message type | Consumers | Payload (`data`) fields |
|---|---|---|---|
| EV-141 Performance Alert Raised | `performance-monitoring.PerformanceAlertRaised.v1` | Notification | `alertId`, `alertRuleId`, `severity`, `metricName`, `observedValue`, `threshold`, `summary{ar,en}`, `recipientsGroup`, `startedAt` |

**Integration events consumed.**

| Event | Message type | Publisher | Payload fields (defined in the publisher design) |
|---|---|---|---|
| EV-087 Match Scores Calculated | `matching.MatchScoresCalculated.v1` | Matching | `calculationId`, `trigger` (JobSeekerChanged / JobPostingChanged / ConfigurationChanged), `jobSeekerId?`, `jobPostingId?`, `configurationVersion`, `pairsScored`, `pairsAboveThreshold`, `averageMatchPercentage`, `durationMilliseconds` |

## 6. Data model

**Adopted stores.** Prometheus and the long-term metric store (time series), Loki (logs), Tempo (traces) and Grafana (dashboards). They are owned by this context and receive telemetry from every deployable. Telemetry is *pushed* to them; no context's database is read.

**Module schema `performance_monitoring`:**

| Table | Key fields | Notes |
|---|---|---|
| `performance_metric` | `name` (PK), `kind`, `unit`, `source_query`, `sla_target` (json) | The catalogue. |
| `health_dashboard` | `key` (PK), `audience_role`, `definition` (json) | Provisioned to Grafana. |
| `alert_rule` | `id`, `metric_name`, `condition`, `for_duration`, `severity`, `recipients_group`, `enabled`, `version` | |
| `alert` | `id`, `alert_rule_id`, `severity`, `observed_value`, `threshold`, `started_at`, `acknowledged_by?`, `acknowledged_at?`, `resolved_at?` | |
| `matching_run_quality` | `calculation_id` (PK), `trigger`, `pairs_scored`, `pairs_above_threshold`, `average_match_percentage`, `duration_ms`, `measured_at` | From EV-087. |
| `metric_history_policy` | `raw_retention_days`, `downsampled_retention_days`, `resolution` | |
| `outbox_message`, `inbox_message` | standard | |

## 7. Integration

| This context is | Counterpart | Pattern | Source | What flows | Implementation |
|---|---|---|---|---|---|
| Downstream (consumer) | Identity & Access | Open Host Service / Conformist | Context Map #16 | Authenticated user, roles and permissions | `Administrator` tokens. Grafana uses OIDC single sign-on against the same identity provider, with roles mapped to dashboard permissions. |
| Downstream (consumer) | Matching | Domain events | Context Map #24 | Matching accuracy, precision and recall metrics (FR-129). Events: EV-087 Match Scores Calculated | Domain events (Context Map #24). EV-087 Match Scores Calculated carries the counts, the timing and the average score of each run. PO-53 turns it into the matching quality series. Precision and recall wait for outcome labels (HS-22). |
| Upstream (supplier) | Notification | Domain events -> Open Host Service | Context Map #21 | Events: EV-141 Performance Alert Raised | EV-141 Performance Alert Raised triggers PO-16, which notifies the on-duty administrators (in-app and email; SMS for Critical, per `EssentialSmsPolicy`). |

**Telemetry from every deployable.** Every module, the AI services, the gateway and the adopted products send OpenTelemetry signals to the collector. This is infrastructure plumbing, not a domain relationship, so it is not in the Context Map.

## 8. Non-functional concerns

| Concern | SRS | How this context meets it |
|---|---|---|
| Monitoring and logging | NFR-43, NFR-44, NFR-102, NFR-132 to NFR-137 | Logs, metrics and traces from all components. Real-time dashboards. Alerting. Log aggregation with retention. |
| SLA tracking | NFR-127, NFR-130, NFR-131 | An availability and latency SLA dashboard. Alert acknowledgement times recorded for escalation. |
| Capacity planning | FR-134, NFR-21 | Downsampled history for 3 years. Growth trend panels. |
| Health checks | NFR-148 | Liveness and readiness endpoints on every module. Synthetic journey checks. |
| Privacy | NFR-39, NFR-40 | Telemetry carries no personal data: user IDs are hashed, there are no request bodies, and front-end telemetry needs consent. |
| Availability of monitoring | NFR-54 | The monitoring stack is replicated, and alerting has an out-of-band channel, so that losing the platform does not also lose the alerts. |

## 9. Build, buy or adopt

**Adopt the open-source observability stack:** OpenTelemetry, Prometheus with a long-term store (for example Grafana Mimir or Thanos), Loki, Tempo, Grafana and Alertmanager.

- They cover FR-128, FR-130 to FR-134 and NFR-132 to NFR-137 with standard tooling.
- A commercial observability service works equally well once hosting is decided.

**Keep in-house** (thin):

- matching quality measurement from EV-087 (PO-53), the only domain-specific metric;
- the SLA metric catalogue and the alert rules, as administrator-editable configuration;
- the alert bridge to EV-141 and Notification.

**Do not build:** a metrics database, a log store or a dashboard engine.

## 10. Open questions

**Event Storming hotspots affecting this context.**

| ID | Hotspot | SRS | Why it matters |
|---|---|---|---|
| HS-22 | Where does 'user satisfaction' for matching (FR-129) come from? No feedback-on-match event exists in the SRS. | FR-129 | Matching accuracy, precision and recall need ground truth (a hire, an application, a rating) that the SRS does not capture. |

**New questions from this design.**

1. **Operations.** Who is on duty for alerts outside working hours (NFR-51 99.0%)? What are the escalation steps (NFR-131)?
2. **Usage telemetry.** Is anonymous front-end usage telemetry acceptable under the cookie consent rules (SRS 4.1 (5)), and is opt-in needed?
3. **Matching satisfaction.** What would count as matching "user satisfaction" (FR-129)? For example a thumbs-up on recommendations. It needs a new event in Recommendation.
