---
title: "00 — Shared Foundations"
type: handover-foundations
generated_from: "Day-3_Clean_Architecture_DDD-Practical_System_Design/04_Technical_Design/README.md"
---

# 00 — Shared Foundations

Every module package (`BC-01` … `BC-20`) builds on this file. The build
pipeline (`BUILD_ORCHESTRATOR.md`) cites its sections by number. Text marked
_(from the design README §x)_ is copied unchanged from the Day 3 Technical
Design README. Everything else is the build contract added for the pipeline.

## 1. Target Stack

> **Human gate G0 confirms this block.** It is filled from the Day 3
> recommendation (design README §5). If you change a line, change it here
> before Phase 1 starts. Nothing else may start while a line is blank.

| Concern | Choice |
|---|---|
| Platform deployable (BC-04 … BC-20) | Java 21, Spring Boot 3, Spring Modulith, Gradle (Kotlin DSL) |
| AI services deployable (BC-01 Matching, BC-02 Recommendation, BC-03 Document Intelligence) | Python 3.12, FastAPI, uv for dependencies |
| Relational database | PostgreSQL 16 with pgvector, one schema per module |
| Messaging | RabbitMQ (topic exchange per module), fed by the outbox |
| Object storage | MinIO (S3-compatible) |
| Search | OpenSearch (BC-08, BC-02, BC-18) |
| Identity provider | Keycloak (BC-15 builds the thin in-house part only) |
| Adopted products | Novu (BC-17), Strapi (BC-18), Power BI (BC-19), APISIX (BC-16), Prometheus/Grafana/Loki/Tempo/Alertmanager (BC-20) |
| Unit and integration tests (Java) | JUnit 5, AssertJ, Testcontainers (PostgreSQL, RabbitMQ) |
| Unit and integration tests (Python) | pytest, testcontainers-python |
| Architecture tests | Java: ArchUnit plus `ApplicationModules.verify()` (Spring Modulith). Python: import-linter contracts |
| Coverage | Java: JaCoCo. Python: coverage.py. Threshold 85% on Domain + Application |
| Mutation testing | Java: PIT (pitest). Python: mutmut. Threshold 70% |
| Formatter and linter | Java: Spotless (google-java-format) and Checkstyle. Python: ruff |
| Local deployment | Docker Compose (`docker-compose.yml` at the project root) |
| Front end | Out of scope for this build. Only the HTTP APIs are built |

**Build scope decision (G0).** The adopted products (Keycloak, Novu, Strapi,
Power BI, APISIX, the observability stack) are not rebuilt. For Generic
modules the pipeline builds only the thin in-house part that the package's
§16 (Build, buy or adopt) names. In local tests these products sit behind
the module's ports and are replaced by test doubles. A product runs in Docker
Compose only where an integration test needs it.

**Simplification allowed at G0.** If the bootcamp prefers one toolchain, the
human may decide to build BC-01 … BC-03 as Java modules inside the platform
first. The module boundary stays the future service boundary (design
README §2.1), so moving them to the AI services later is a deployment change.

## 2. Architecture overview

### 2.1 Style: modular monolith, plus AI services and adopted products

{{README:2.1}}

### 2.3 How contexts communicate

{{README:2.3}}

### 2.4 Phasing

{{README:2.4}}

## 3. Conventions shared by every module

### 3.1 Naming

{{README:3.1}}

### 3.3 API conventions

{{README:3.3}}

### 3.4 Authentication and authorization

{{README:3.4}}

### 3.6 Localisation, accessibility and culture

{{README:3.6}}

### 3.7 Audit and logging

{{README:3.7}}

### 3.8 Time as an actor

{{README:3.8}}

## 4. Module layering and the dependency rule

Every module (Bounded Context) has exactly five layers. Each layer is its own
Gradle subproject (Java) or package (Python), so the rule below can be
checked by a script.

| Layer | Holds | May depend on |
|---|---|---|
| `Domain` | Aggregates, entities, value objects, domain services, domain events, repository interfaces | `BuildingBlocks` only |
| `Application` | Command and query handlers, validators, DTOs, port interfaces (§9.2 of the package) | `Domain`, `BuildingBlocks`, other modules' `Contracts` |
| `Infrastructure` | Repositories, ORM mappings, migrations, port adapters, outbox and inbox wiring, schedulers | `Application`, `Domain`, `BuildingBlocks`, the ORM and drivers |
| `Api` | REST controllers, event consumers, the module's single composition entry point | `Application`, `Contracts`, `BuildingBlocks` |
| `Contracts` | Integration events (package §8.1) and the public API interface (§9.3) with its DTOs | nothing |

Rules the architecture tests enforce (Phase 1.2):

1. `Domain` depends on nothing except `BuildingBlocks`.
2. `Contracts` depends on nothing.
3. Only `Infrastructure` references the ORM or persistence library.
4. A module references another module only through that module's `Contracts`.
5. No foreign key crosses a module schema (checked on the migrations).
6. Every module schema has `outbox_message` and `inbox_message` (§6.5).

The host calls one composition entry point per module (for example
`JobPostingModule.register(...)`). Nothing else in a module is public.

## 5. Shared kernel (`BuildingBlocks`)

| Type | Behaviour every module relies on |
|---|---|
| `Entity<TId>` | Equality by id. |
| `AggregateRoot<TId>` | Raises domain events (`raise(event)`), exposes and clears them (`pullDomainEvents()`), carries `version` for optimistic locking. |
| `ValueObject` | Structural equality; immutable. Created only through `create(...)`, which returns `Result<T>`. |
| Strongly typed ids | One id type per aggregate (`JobPostingId`, `EmployerId`). UUIDv7, generated in the domain. Two id types never compare equal. |
| `Result` / `Result<T>` | The return type of every operation that can fail for an expected reason. Holds a value or an `Error`. |
| `Error` | `code` (exact string from §6.7 or the package §12.2), `message` (bilingual `{ar,en}`), optional `field` errors. |
| `LocalizedText` | `{ ar, en }`; at least one language present. |
| `Clock` | Injected source of UTC time. Domain code never reads the system clock. |
| `DomainEvent` | Past-tense record with `occurredOnUtc`. |
| `IntegrationEvent` | `eventId` (UUIDv7) and `occurredOnUtc`, plus the payload of package §8.1. Serialised in the envelope of §6.6. |
| Command and query bus | A thin in-house dispatcher: `send(command)` and `ask(query)`, with a pipeline for validation, logging, the unit of work and the outbox flush. |

## 6. Conventions

### 6.1 Domain-event dispatch

Domain events raised by an aggregate are dispatched **after** the aggregate
is saved, inside the same unit of work. A handler that turns a domain event
into an integration event writes it to the outbox (§6.2); it never calls the
broker.

### 6.2 Transactional outbox

Integration events are written to `outbox_message` in the **same database
transaction** as the aggregate change. A relay publishes pending rows to the
module's topic exchange and marks them sent. A broker outage therefore never
loses an event and never blocks a command.

### 6.3 Inbox (idempotent consumers)

Every consumer of an integration event records the event's `id` in
`inbox_message` in the same transaction as its reaction. An event whose `id`
is already recorded is skipped. Delivering the same event twice is a no-op.

### 6.4 Persistence

{{README:3.5}}

### 6.5 Messaging tables (in every module schema)

| Table | Columns |
|---|---|
| `outbox_message` | `id` (uuid, = event id), `type` (message type), `subject`, `payload` (jsonb, the full envelope), `occurred_at`, `published_at` (null until sent), `attempts` |
| `inbox_message` | `id` (uuid, = event id), `type`, `received_at`, `processed_at` |

### 6.6 Integration event envelope and versioning

{{README:3.2}}

**Versioning policy (decided by the design, confirmed at G2).** Rule 4
above: adding an optional field keeps `v1`; a breaking change publishes `v2`
alongside `v1` until every consumer has moved.

### 6.7 Error codes and HTTP statuses

Errors use RFC 9457 Problem Details (§3.3) with an extra `code` field. The
`code` is the exact `Error.Code` the `Result` carries, so tests can assert it.

**Common codes** (every module):

| HTTP | Code | When |
|---|---|---|
| 400 | `E-BAD-REQUEST` | The request cannot be parsed. |
| 401 | `E-UNAUTHENTICATED` | No valid token. |
| 403 | `E-FORBIDDEN` | The role or ownership check fails (§3.4). |
| 404 | `E-NOT-FOUND` | The resource does not exist or the caller may not see it. |
| 409 | `E-INVALID-STATE-TRANSITION` | A command is not allowed from the aggregate's current state (a state machine in package §6). |
| 409 | `E-CONFLICT` | Any other conflict the package does not name. |
| 412 | `E-VERSION-CONFLICT` | `If-Match` does not match the current version. |
| 413 | `E-PAYLOAD-TOO-LARGE` | An upload is over the size limit. |
| 415 | `E-UNSUPPORTED-MEDIA-TYPE` | An upload has a type that is not accepted. |
| 422 | `E-VALIDATION` | Field validation fails; `errors[]` names each field. |
| 429 | `E-TOO-MANY-REQUESTS` | A rate limit or attempt limit is reached. |

Module-specific codes are listed in each package's §12.2 and are named
`E-<MODULE>-<REASON>`, where `<MODULE>` is the module slug in upper case.

## 7. Testing

| Level | What | Where | Written by |
|---|---|---|---|
| Domain unit (package §13.1) | Aggregates, value objects, state machines. Pure: no doubles, no I/O | per module unit test project | builder (TDD) |
| Application acceptance (§13.2, §14.2) | Each use case through the bus, ports replaced by test doubles. Assert `Result`, `Error.Code`, events raised, query results | per module application test project | test-designer, then locked |
| Integration (§13.3) | Repositories, migrations, outbox, inbox and endpoints against a real PostgreSQL (and RabbitMQ where needed) in Testcontainers | per module integration test project | test-designer, then locked |
| Architecture (§4) | The six rules of §4 | `tests/architecture` | architect |
| System (Phase 4) | Event flows and the flows of `Event_Catalog.md` through the real outbox and inbox | `tests/system` | integration-engineer |

- Tests are named for the requirement and carry its id, for example
  `BC07_AC05_auto_close_expires_posting_when_deadline_passes`.
- No skip or ignore markers. No assertions on internal calls, except on a
  port whose call is the behaviour (a notification port).
- Coverage ≥ 85% on Domain + Application (the SRS asks for 80%, NFR-104).

## 8. Cross-cutting non-functional requirements

{{README:4}}

## 9. Module index

{{MODULE_INDEX}}

## 10. Open questions that cut across modules

{{README:7}}

### Assumptions made in the design set

{{README:8}}
