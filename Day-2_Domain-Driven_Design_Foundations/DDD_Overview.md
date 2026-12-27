# Domain-Driven Design overview

This overview covers DDD in the order a design is built. First comes **strategic design**: where the boundaries go. Then comes **tactical design** inside one bounded context: how that context is built.

The running example is the AI-Driven Job Matching Platform from the SRS used on Days 2 and 3. The figures come from the Day 3 artifacts linked in each section.

```text
Domain  ->  Bounded contexts  ->  Context map   (how the contexts depend on each other)
                              ->  Event map     (which domain events cross which boundary)
```

---

## Part 1: Strategic design

### 1. Domain

A domain is the business problem area the software serves. It splits into subdomains, each typed by how much it matters to the business:

- **Core:** where the competitive advantage lies. Build in-house, with the most investment.
- **Supporting:** needed for the core to work but not unique. A simpler model is acceptable.
- **Generic:** common problems such as identity, notification or content. Buy or adopt.

The Job Matching SRS has 15 domains: 1 core (AI Job Matching & Recommendation), 8 supporting and 6 generic. The Day 3 list is the reference used here ([Bounded Contexts](../Day-3_Clean_Architecture_DDD-Practical_System_Design/01_Context_Map/Bounded%20Contexts.md)). The Day 2 teams sorted the same SRS in [Domains.xlsx](01_Identify_Domains/Domains.xlsx).

### 2. Bounded context

A bounded context is the boundary inside which one model and one ubiquitous language apply. The same word can mean different things in two contexts, so each context keeps its own model. A domain can hold several contexts.

The core domain holds three of the platform's 20 contexts:

| Bounded context | Key aggregates and entities | Its language |
|---|---|---|
| Matching | MatchScore, RankedJobList, CandidateShortlist | match score, minimum match threshold, shortlist |
| Recommendation | JobRecommendation, CandidateRecommendation, TalentPool | recommended jobs, talent pool, collaborative filtering |
| Document Intelligence (CV & Job Ad Analysis) | ParsedResume, JobDescriptionAnalysis | confidence score, standardised skill |

### 3. Context map

The context map shows which contexts depend on which, and the integration pattern on each relationship. The Day 3 map has 24 rows. Its patterns:

- **Customer / Supplier:** the downstream context needs data the upstream serves. Job Seeker Profile supplies the job seeker vector to Matching (row 5).
- **Published Language:** a shared, documented vocabulary. Skills & Occupation Taxonomy publishes job categories and required skills to Job Posting (row 2).
- **Anti-Corruption Layer:** the downstream translates an outside model so it does not leak in. Partner Job Integration translates partner jobs to the platform schema before Job Posting sees them (row 12).
- **Open Host Service:** a context offers one stable protocol to many consumers. Identity & Access serves every context (row 16).
- **Domain events:** contexts react to each other's events. Matching publishes its accuracy metrics to System Performance Monitoring (row 24).

Matching is downstream of three contexts (Job Seeker Profile, Job Posting and Document Intelligence) and upstream of Recommendation (rows 5 to 8).

Source: [Bounded Contexts](../Day-3_Clean_Architecture_DDD-Practical_System_Design/01_Context_Map/Bounded%20Contexts.md).

### 4. Event map

The event map comes from Event Storming. It places each domain event on a timeline, in the context that owns it, and shows which contexts react to it. The Job Matching storm found:

- **144 domain events**, 81 of them integration events that another context reacts to.
- **57 policies**: "whenever this event happens, then issue this command" rules. Policy PO-10 says that whenever a job posting is published, edited, renewed or re-analysed, Matching recalculates that posting's match scores.
- **29 hotspots**: open questions for the business to answer. The biggest is HS-01: the SRS has no apply or hire requirement, so no Job Application context exists.
- **12 end-to-end flows**. FL-03, employer job posting to shortlist, runs 12 steps across 8 contexts: Job Posting Drafted, Job Description Analysed, Job Posting Published, ..., Match Scores Calculated, Candidates Ranked for Job Posting, Candidate Shortlist Generated, ..., Candidate Saved to Talent Pool.

The event map also found 27 context-to-context flows that the context map does not show. The two artifacts check each other: the context map says who depends on whom, and the event map shows the flows that actually run.

Sources: [Event Storming](../Day-3_Clean_Architecture_DDD-Practical_System_Design/03_Event_Storming/Event%20Storming.md) and [Event Map.drawio](../Day-3_Clean_Architecture_DDD-Practical_System_Design/03_Event_Storming/Event%20Map.drawio).

---

## Part 2: Tactical design inside one bounded context

Tactical design decides how one bounded context is built. Its building blocks:

| Building block | Meaning |
|---|---|
| Entity | An object with an identity that lasts over time. |
| Value object | Described only by its values. It has no identity and is replaced, not changed. |
| Aggregate | A cluster of objects changed together and kept consistent by one root. |
| Domain service | Domain logic that does not belong to one entity. |
| Repository | Loads and saves aggregates. |
| Domain event | Something that happened in the domain, published for other contexts. |
| Policy | A rule that reacts to an event by issuing a command. |

The example is the **Matching** context. Its full design is in [Technical Design: Matching](../Day-3_Clean_Architecture_DDD-Practical_System_Design/04_Technical_Design/Matching/Technical%20Design.md).

### Aggregates and the invariants they protect

An invariant is a rule that must always hold. Each aggregate root protects its own invariants, so no caller can break them.

| Aggregate root | Invariant it protects |
|---|---|
| MatchingConfiguration | Factor weights are each 0 or more and sum to 1.00. The minimum threshold is 0 to 100%. Every change increments `version`. |
| MatchScore | A score is valid only while the versions of its seeker and job vectors still match. No score exists for an inactive posting. |
| RankedJobList | Entries are sorted by match percentage, highest first, and each is at or above the threshold in force. |
| CandidateShortlist | The ranking is sorted highest first. The shortlist is its first N entries. |

### Value objects, services and read models

- **Value objects:** `FactorWeights`, `FactorScore`, `RankedJobEntry`, `CandidateEntry` and `MatchPercentage`. Two equal values are the same value.
- **Domain service:** `MatchScoringService.score(seeker, job, configuration)` returns a `MatchScore`. Six factor calculators, one per FR-71 factor, each give a value from 0 to 1, and the service applies the weights. Score = sum of (weight × factor score) × 100.
- **Read models:** `JobSeekerVector` and `JobVector` are local snapshots of what Matching needs. They stay current from events published by Job Seeker Profile, Job Posting and Document Intelligence.

### Commands, events and policies

The chain below runs inside Matching. Each arrow is either a policy or a command handler:

```text
Job Seeker Profile Updated (EV-029, from another context)
  -> PO-09 -> Calculate Match Scores        -> Match Scores Calculated (EV-087)
  -> PO-11 -> Rank Jobs by Match Percentage -> Jobs Ranked for Job Seeker (EV-088)
           -> Rank Candidates               -> Candidates Ranked for Job Posting (EV-089)
  -> PO-12 -> Generate Top-N Shortlist      -> Candidate Shortlist Generated (EV-090)
```

### How this maps to Clean Architecture

The Day 3 design places these pieces in layers:

- **Domain layer:** the four aggregates, the read models, the domain services and the repository interfaces.
- **Application layer:** one handler per command, for example `CalculateMatchScoresHandler`.
- **Infrastructure layer:** the repositories, built on PostgreSQL with pgvector.

Dependencies point inward only. The Domain layer depends on nothing else in the system.

---

## Where to go next

- [Day 2 README](README.md): the core concepts, the key terms and the Hands-On 1 worksheets.
- [Day 3 README](../Day-3_Clean_Architecture_DDD-Practical_System_Design/README.md): the same SRS taken from context map to technical design.
