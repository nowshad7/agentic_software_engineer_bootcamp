# Technical Design: Partner API Access

| Field | Value |
|---|---|
| Bounded Context | Partner API Access |
| Domain | API Management (Generic) |
| SRS | section 3.1.3, 3.4.3; FR-23, FR-110 to FR-114 |
| Key aggregates / entities (Context Map) | ApiClient, ApiKey / Token, UsageLimit, ApiVersion |
| User stories | 6 (0 Must = SRS SHALL, Phase 1; 6 Should = SRS SHOULD, Phase 2) |
| Domain events owned | 4 (3 integration events) |
| Events consumed from other contexts | 0 |
| Module / message prefix | `partner-api-access` |

_Sources: Annex A SRS (Sections 3 to 6), `01_Context_Map/Bounded Contexts.md`, `03_Event_Storming/Event Storming.xlsx`, `02_User_Stories/Partner API Access/`. Conventions shared by every context are in [the Technical Design README](../README.md). Anything not stated in those sources is marked **Assumption**._

## 1. Purpose and scope

**Responsibility.** Partner API Access controls how external systems, mainly partner job sites, reach the platform's API:

- a unique API key or token per partner, with optional IP allow-listing, usage limits and expiry (FR-23);
- OAuth 2.0 (FR-113);
- a RESTful JSON API framework (FR-110, FR-111);
- documentation with examples and testing tools (FR-34, FR-112);
- versioning for backward compatibility (FR-114).

**Domain and type.** It belongs to API Management, a **Generic** domain. **Adopt an API gateway** (Context Map).

- This context keeps a thin module for the partner credential lifecycle and the version catalogue, and configures the gateway through its admin API.
- It is the **Open Host Service** in front of Partner Job Integration (Context Map #13). It emits events but consumes none, as expected of an adopted host (Event Storming section 6).
- All its FRs are SHOULD, so it is **Phase 2**. Phase 1 still routes the front end through the same gateway, so the gateway exists from day one.

**In scope (user stories).**

| ID | Story | Actor | Priority | SRS |
|---|---|---|---|---|
| [US-027](../../02_User_Stories/Partner%20API%20Access/US-027%20Issue%20Partner%20API%20Key%20or%20Token.md) | Issue Partner API Key or Token | External Job Site | Should | FR-23 |
| [US-028](../../02_User_Stories/Partner%20API%20Access/US-028%20Control%20Partner%20Access%20with%20IP%20Whitelist%2C%20Usage%20Limits%20and%20Expiry.md) | Control Partner Access with IP Whitelist, Usage Limits and Expiry | MoL / PEF Administrator | Should | FR-23 |
| [US-117](../../02_User_Stories/Partner%20API%20Access/US-117%20RESTful%20JSON%20Integration%20API.md) | RESTful JSON Integration API | External Job Site | Should | FR-110, FR-111 |
| [US-118](../../02_User_Stories/Partner%20API%20Access/US-118%20API%20Documentation%20with%20Examples%20and%20Testing%20Tools.md) | API Documentation with Examples and Testing Tools | External Job Site | Should | FR-112 |
| [US-119](../../02_User_Stories/Partner%20API%20Access/US-119%20OAuth%202.0%20API%20Authentication.md) | OAuth 2.0 API Authentication | External Job Site | Should | FR-113 |
| [US-120](../../02_User_Stories/Partner%20API%20Access/US-120%20API%20Versioning%20for%20Backward%20Compatibility.md) | API Versioning for Backward Compatibility | External Job Site | Should | FR-114 |

**Out of scope.**
- *What partners do with the API.* Job intake, mapping, sync and logs are Partner Job Integration.
- *End-user sign-in.* That is Identity & Access. Partner OAuth clients are registered in the identity provider, but their lifecycle is driven from here.
- *Approving a partner site (FR-97).* That is Partner Job Integration (HS-13).

## 2. Clean Architecture layers

```mermaid
flowchart TB
  subgraph InterfaceLayer["Interface layer"]
    InterfaceItems["ApiClientAdministrationController (REST, administrators)<br/>ApiVersionController (REST, administrators)<br/>DeveloperPortal (Swagger UI and docs, public and partner)<br/>CredentialExpiryScheduler<br/>GatewayUsageCollector"]
  end
  subgraph ApplicationLayer["Application layer"]
    ApplicationItems["RegisterApiClientHandler<br/>IssueApiKeyOrTokenHandler<br/>RotateCredentialHandler<br/>RevokeCredentialHandler<br/>ConfigureIpWhitelistAndUsageLimitsHandler<br/>ExpireTokenHandler<br/>PublishApiVersionAndSchemaHandler<br/>DeprecateApiVersionHandler<br/>Query handlers (clients, usage, versions)<br/>Ports: GatewayConfigurationPort, OAuthClientRegistryPort, SchemaRegistryPort, EventPublisher"]
  end
  subgraph DomainLayer["Domain layer"]
    DomainItems["ApiClient<br/>ApiKey<br/>Token<br/>UsageLimit<br/>ApiVersion<br/>CredentialPolicy<br/>Repository interfaces"]
  end
  subgraph InfrastructureLayer["Infrastructure layer"]
    InfrastructureItems["Apache APISIX (key-auth, openid-connect / JWT, ip-restriction, limit-count, consumers, versioned routes)<br/>APISIX admin API client<br/>Keycloak client-credentials clients<br/>OpenAPI documents and Swagger UI hosting<br/>PostgreSQL<br/>Outbox"]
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
| Aggregate root | `ApiClient` | An external system allowed to call the API. It is linked to a `PartnerSite` ID, has an environment (Sandbox / Production), a status (Active / Suspended / Revoked), contacts, and its credentials and limits. |
| Entity | `ApiKey` / `Token` | One credential: an API key, where only a hash is kept and the key is shown once, or an OAuth 2.0 client-credentials client. Has an issued time, expiry, last use and status. At most two active credentials at a time, so a credential can be rotated without downtime. |
| Value object | `UsageLimit` | Requests per minute and per day, maximum payload size, and an IP allow-list (CIDR list, optional) (FR-23). |
| Aggregate | `ApiVersion` | Major version (`v1`), schema version, status (Published, Deprecated, Retired), changelog, sunset date, and the OpenAPI document reference (FR-34, FR-114). |
| Domain service | `CredentialPolicy` | Default expiry, rotation window and maximum lifetime. **Assumption**: keys expire after 12 months; production credentials need an approved partner (HS-13). |
| Domain events | EV-012, EV-056, EV-057, EV-061 | |
| Repository interfaces | `ApiClientRepository`, `ApiVersionRepository` | |

### Application layer

| Use case (handler) | Kind | Event Storming command | Stories | Emits |
|---|---|---|---|---|
| `RegisterApiClientHandler` | Command (for an approved partner site) | - (**Assumption**: precedes key issuance) | US-027 | none |
| `IssueApiKeyOrTokenHandler` | Command | Issue API Key or Token | US-027, US-119 | EV-056 Partner API Key Issued |
| `RotateCredentialHandler`, `RevokeCredentialHandler` | Command (**Assumption**: lifecycle beyond the Event Storming) | - | US-028 | none |
| `ConfigureIpWhitelistAndUsageLimitsHandler` | Command | Configure IP Whitelist and Usage Limits | US-028 | EV-057 Partner Access Limits Configured |
| `ExpireTokenHandler` | Command (scheduler) | Expire Token | US-028 | EV-061 Partner API Token Expired |
| `PublishApiVersionAndSchemaHandler` | Command | Publish API Version and Schema | US-117, US-118, US-120 | EV-012 API Version Published |
| `DeprecateApiVersionHandler` | Command (**Assumption**) | - | US-120 | none |
| `GetApiClientsQueryHandler`, `GetUsageQueryHandler`, `GetApiVersionsQueryHandler` | Queries | - | US-028, US-118, US-120 | - |

**Ports (driven).**

| Port | Purpose | Adapter |
|---|---|---|
| `GatewayConfigurationPort` | Creates gateway consumers, attaches key-auth or JWT, IP restriction and rate limits, and publishes versioned routes | APISIX admin API |
| `OAuthClientRegistryPort` | Creates and disables OAuth 2.0 client-credentials clients (FR-113) | Keycloak admin API (Identity & Access's identity provider, partner realm) |
| `SchemaRegistryPort` | Stores and serves the OpenAPI documents and examples | Object storage, plus Swagger UI hosting |
| `EventPublisher` | Integration events | Outbox |

### Infrastructure layer

**Apache APISIX** in front of every API, both `/api/v1` and `/partner/v1`:

- Partner routes require key-auth or a valid client-credentials JWT, then IP restriction and quotas.
- The gateway injects a trusted `X-Partner-Site-Id` header and strips any such header the client sends.

**Usage metering.** Gateway access logs feed request counts per client into System Performance Monitoring. They also feed the partner's usage view.

**Persistence.** PostgreSQL schema `partner_api_access`.

### Interface layer

- Admin REST under `/api/v1/partner-access`.
- A public developer portal (`/developers`) with Swagger UI, examples and a "try it" console bound to the **sandbox** environment (FR-26, FR-112).
- The expiry scheduler.

## 3. Domain model

**Aggregates and invariants.**

- **`ApiClient`**
  - Belongs to exactly one partner site and one environment.
  - Production clients need the partner site to be Approved and SandboxValidated in Partner Job Integration (HS-13, **Assumption**).
  - At most two active credentials per client. Issuing a third requires revoking one.
- **`ApiKey` / `Token`**
  - The secret is shown once at issuance, and only its hash is stored (NFR-32).
  - An expired or revoked credential is rejected at the gateway immediately (PO-57 is a second check in Partner Job Integration).
- **`UsageLimit`**
  - Values within the platform maxima.
  - IP entries must be valid CIDR blocks.
- **`ApiVersion`**
  - A published version is never changed incompatibly.
  - Deprecation needs a sunset date at least 6 months ahead (**Assumption**).
  - The current and previous major versions are served together (FR-114).

```mermaid
classDiagram
  class ApiClient {
    <<AggregateRoot>>
    +ApiClientId id
    +PartnerSiteId partnerSiteId
    +Environment environment
    +ClientStatus status
    +UsageLimit usageLimit
    +List~ApiCredential~ credentials
    +issueCredential(CredentialType type, CredentialPolicy policy) IssuedSecret
    +configureLimits(UsageLimit limit)
    +expire(CredentialId credentialId)
    +revoke(CredentialId credentialId)
  }
  class ApiCredential {
    <<Entity>>
    +CredentialId id
    +CredentialType type
    +String secretHash
    +Instant issuedAt
    +Instant expiresAt
    +CredentialStatus status
  }
  class UsageLimit {
    <<ValueObject>>
    +int requestsPerMinute
    +int requestsPerDay
    +int maxPayloadKilobytes
    +List~String~ ipAllowList
  }
  class ApiVersion {
    <<AggregateRoot>>
    +String majorVersion
    +String schemaVersion
    +VersionStatus status
    +Date sunsetDate
    +String openApiDocumentReference
    +publish()
    +deprecate(Date sunsetDate)
  }
  class CredentialPolicy {
    <<DomainService>>
    +Duration defaultLifetime
    +Duration rotationWindow
  }
  ApiClient *-- "0..2" ApiCredential
  ApiClient *-- UsageLimit
  CredentialPolicy ..> ApiCredential
```

In code, `ApiCredential` is the common type of the Context Map's `ApiKey` / `Token`. `CredentialType` is ApiKey or OAuthClient.

## 4. Commands, events and policies

**Commands and the events they produce (owned events).**

| ID | Domain event | Command | Actor / trigger | Aggregate | Integration event? Consumers | SRS | Pivotal |
|---|---|---|---|---|---|---|---|
| EV-012 | API Version Published | Publish API Version and Schema | MoL/PEF Administrator | ApiVersion | Y: Partner Job Integration | FR-34, FR-110, FR-111, FR-112, FR-114 | N |
| EV-056 | Partner API Key Issued | Issue API Key or Token | MoL/PEF Administrator | ApiClient / ApiKey | Y: Partner Job Integration | FR-23, FR-113 | Y |
| EV-057 | Partner Access Limits Configured | Configure IP Whitelist and Usage Limits | MoL/PEF Administrator | UsageLimit | N | FR-23 | N |
| EV-061 | Partner API Token Expired | Expire Token | Time (scheduler) | ApiKey / Token | Y: Partner Job Integration | FR-23 | N |

Basis noted in the Event Storming for these events:

- EV-012 API Version Published: SRS + assumption: the platform's integration team (here an administrator) publishes versions.
- EV-056 Partner API Key Issued: SRS (SHOULD) + assumption: an administrator issues the key after MoL/PEF accept the partner (FR-97).

**Events consumed from other contexts.**

This context consumes no domain events from other contexts.

**Policies owned by this context.**

The Event Storming assigns no policy to this context.

**End-to-end flows this context takes part in.**

- **FL-04 Partner onboarding and job push**: steps 2 (Partner API Key Issued).

## 5. API design

**Administration REST endpoints.** Base path `/api/v1/partner-access`. Each endpoint below is a separate list item.

- **`POST /clients`**
  - Request: `{ partnerSiteId, environment, contacts }`.
  - Response: `201 { apiClientId }`, or `409` if the partner is not approved for production.
  - Role: `Administrator`.
  - Story: US-027.
- **`POST /clients/{apiClientId}/credentials`**
  - Request: `{ type: ApiKey / OAuthClient, expiresAt? }`.
  - Response: `201 { credentialId, secret (shown once), clientId?, expiresAt }`.
  - Role: `Administrator`.
  - Stories: US-027, US-119.
- **`POST /clients/{apiClientId}/credentials/{credentialId}/revoke`**
  - Response: `200`.
  - Role: `Administrator`.
  - Story: US-028.
- **`PUT /clients/{apiClientId}/limits`**
  - Request: `{ requestsPerMinute, requestsPerDay, maxPayloadKilobytes, ipAllowList[] }`.
  - Response: `200`, or `422`.
  - Role: `Administrator`.
  - Story: US-028.
- **`GET /clients`**
  - Response: the clients, with status, expiry, last use and usage this month.
  - Role: `Administrator`.
  - Story: US-028.
- **`GET /versions`**
  - Response: `[{ majorVersion, schemaVersion, status, sunsetDate, docsUrl }]`.
  - Role: any (public).
  - Story: US-120.
- **`POST /versions`**
  - Request: `{ majorVersion, schemaVersion, openApiDocument, changelog }`.
  - Response: `201`. **Publishes EV-012.**
  - Role: `Administrator`.
  - Stories: US-117, US-118, US-120.
- **`POST /versions/{majorVersion}/deprecate`**
  - Request: `{ sunsetDate }`.
  - Response: `200`.
  - Role: `Administrator`.
  - Story: US-120.

**OAuth 2.0 for partners** (FR-113, US-119):

- Token endpoint: `POST /realms/partners/protocol/openid-connect/token`, with `grant_type=client_credentials`.
- Returns a short-lived JWT, which the gateway validates on `/partner/v1`.

**Developer portal:** `/developers`. It has the Swagger UI for each published version, request and response examples, error code tables (with Partner Job Integration), and the sandbox console (US-118).

**Integration events published.**

| Event | Message type | Consumers | Payload (`data`) fields |
|---|---|---|---|
| EV-012 API Version Published | `partner-api-access.APIVersionPublished.v1` | Partner Job Integration | `majorVersion`, `schemaVersion`, `status` (Published / Deprecated), `changelogUrl`, `sunsetDate?`, `publishedAt` |
| EV-056 Partner API Key Issued | `partner-api-access.PartnerAPIKeyIssued.v1` | Partner Job Integration | `apiClientId`, `partnerSiteId`, `credentialId`, `credentialType` (ApiKey / OAuthClient), `environment`, `expiresAt`, `issuedAt` (never the secret) |
| EV-061 Partner API Token Expired | `partner-api-access.PartnerAPITokenExpired.v1` | Partner Job Integration | `apiClientId`, `partnerSiteId`, `credentialId`, `expiredAt` |

EV-057 Partner Access Limits Configured is not an integration event: the limits are enforced by the gateway, and no other context reacts to them.

**Integration events consumed.**

None.

## 6. Data model

**Gateway configuration (adopted).** APISIX stores consumers, plugins and routes in its own configuration store. It is written only by this module.

**Module schema `partner_api_access`:**

| Table | Key fields | Notes |
|---|---|---|
| `api_client` | `id`, `partner_site_id`, `environment`, `status`, `contacts` (json), `requests_per_minute`, `requests_per_day`, `max_payload_kilobytes`, `ip_allow_list[]`, `version` | |
| `api_credential` | `id`, `api_client_id`, `type`, `secret_hash?`, `oauth_client_id?`, `issued_at`, `expires_at`, `last_used_at`, `status` | |
| `api_version` | `major_version`, `schema_version`, `status`, `openapi_document_key`, `changelog`, `sunset_date?`, `published_at` | PK (`major_version`, `schema_version`). |
| `client_usage_daily` | `api_client_id`, `day`, `requests`, `rejected_requests`, `quota_exceeded` | From the gateway logs. |
| `outbox_message` | standard | |

## 7. Integration

| This context is | Counterpart | Pattern | Source | What flows | Implementation |
|---|---|---|---|---|---|
| Downstream (consumer) | Identity & Access | Open Host Service / Conformist | Context Map #16 | Authenticated user, roles and permissions | Partner OAuth clients live in a separate identity provider realm, managed through `OAuthClientRegistryPort`. Administrators use `Administrator` tokens. This context relies on Identity & Access's provider; it does not duplicate it. |
| Upstream (supplier) | Partner Job Integration | Open Host Service | Context Map #13 | Authenticated partner API calls (keys, OAuth 2.0, versioning). Events: EV-012 API Version Published, EV-056 Partner API Key Issued, EV-061 Partner API Token Expired | **Open Host Service.** The gateway authenticates each partner call, enforces the FR-23 controls, and forwards a trusted `partnerSiteId`. Partner Job Integration trusts that header and never handles credentials. EV-056 marks onboarding progress, EV-061 triggers PO-57 (refuse pushes), and EV-012 triggers PO-56 (tell partners about a new version). The published OpenAPI document plus the standard job schema form the **Published Language** that partners code against. |

## 8. Non-functional concerns

| Concern | SRS | How this context meets it |
|---|---|---|
| Security | NFR-30, NFR-32, NFR-45, NFR-48 | TLS 1.3 at the gateway. Hashed keys, shown once. Client-credentials JWTs. IP allow-lists. Per-client quotas. A web application firewall on public routes. |
| Backward compatibility | FR-114, NFR-117 | Major version in the path. The previous major version stays served until its sunset. Additive changes within a version. |
| Documentation | FR-34, FR-112, NFR-152 | OpenAPI 3.1 per version, Swagger UI, examples, error catalogue and sandbox console. |
| Availability | NFR-54, NFR-57 | Gateway nodes are stateless and run two or more behind the load balancer, with configuration in a replicated store. |
| Observability | NFR-130, NFR-133 | Gateway metrics and access logs go to System Performance Monitoring. Alerts on quota abuse and error spikes. |

## 9. Build, buy or adopt

**Adopt Apache APISIX** (Apache-2.0). Its open-source plugins cover key-auth, JWT/OIDC, ip-restriction, limit-count/limit-req, consumers and routes, which is everything FR-23, FR-113 and FR-114 need.

- Swagger UI and OpenAPI tooling serve the documentation.
- Partner OAuth 2.0 uses the identity provider already adopted by Identity & Access.
- An equivalent gateway (for example Kong, or a cloud API gateway once hosting is decided) would work behind the same ports.

**Keep in-house** (thin):

- the `ApiClient` and credential lifecycle and its link to `PartnerSite`;
- expiry scheduling and the EV-056 / EV-061 events;
- the version catalogue and EV-012;
- a usage summary for administrators.

**Do not build:** request authentication, rate limiting, routing or a developer portal framework.

## 10. Open questions

**Event Storming hotspots affecting this context.**

| ID | Hotspot | SRS | Why it matters |
|---|---|---|---|
| HS-13 | Who approves a partner job site? FR-97 integrates sites 'based on recommendations by MoL and PEF', and FR-26 offers a sandbox. Is MoL/PEF approval and a passed sandbox test required before a key is issued? | FR-22, FR-23, FR-26, FR-97 | Decides whether Partner Site Registered is followed by an approval step, and whether sandbox validation is a pivotal gate. |

**New questions from this design.**

1. **Credential type.** Will partners get API keys, OAuth 2.0 clients, or a choice? FR-23 says "API key or token"; FR-113 says OAuth 2.0.
2. **Default limits.** What default usage limits and credential lifetime should apply per partner?
3. **Other API consumers.** Will any external system other than partner job sites (for example the future LMIS) use the API? If so, those clients need their own scopes.
