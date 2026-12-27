---
title: "Build Orchestrator — AI-Driven Job Matching Platform"
type: build-orchestrator
created: 2026-11-26
project_root: "Project Setup"
inputs:
  - <project_root>/Vault/Handover_Packages/00-Shared-Foundations.md
  - <project_root>/Vault/Handover_Packages/BC-01 … BC-20
  - <project_root>/Vault/Stories/ (Context_Map, Event_Catalog, BC_Mapping, Stories_Index, US-*.md)
agents: .claude/agents/   (Agentic Setup folder, next to this file)
state: <project_root>/build/
---

> **Where things live.** This playbook and the agent definitions in
> `.claude/agents/` sit at the Agentic Setup folder (`/home/robiulhasannowshad/firstmate/projects/agentic_software_engineer_bootcamp/Agentic Setup`), so the
> pipeline is kept separate from the project it builds. Run Claude Code from
> the Agentic Setup folder, so it picks up the agents. **Every other relative path in
> this file (`Vault/`, `build/`, `src/`, `tests/`, `scripts/`,
> `docker-compose.yml`, `HANDOVER.md`) is relative to `PROJECT_ROOT` =
> `/home/robiulhasannowshad/firstmate/projects/agentic_software_engineer_bootcamp/Agentic Setup/Project Setup`.** Every brief passes
> `PROJECT_ROOT`. To point the pipeline at another project, change
> `project_root` above.

# Build Orchestrator — AI-Driven Job Matching Platform

This file is the playbook for the **main Claude Code session**. When told
"run the build", the main session follows it step by step. The main session is
the **orchestrator**: it plans, dispatches subagents, reads their reports and
the gate results, updates the build state, and asks the human for decisions.
**It never writes production code or tests itself.**

The inputs are the 21 handover packages in `Vault/Handover_Packages/` and the
stories in `Vault/Stories/`. The output is a running modular monolith
(20 modules: the platform plus the AI services), deployed locally with Docker Compose. Every acceptance criterion
in each package's §14.2 is covered by a test that passes.

---

## 1. Design principles (why the pipeline looks like this)

1. **Gates are scripts, not agents.** Anything with a yes/no answer
   (does it compile, do the tests pass, is coverage ≥ 85%, are the layering
   rules followed, did a locked test change) is checked by a script that
   returns an exit code. Agents read the script output; they never *report*
   a pass. An LLM saying "all tests pass" is not evidence.
2. **The builder never marks its own work.** Acceptance tests are written by
   a different agent *before* the code, then **locked** (hashed). The builder
   may add unit tests but may not edit, skip or delete a locked test. The
   gate fails if a locked file's hash changes.
3. **Fresh context per role.** Reviewers get the diff, the package and the
   gate output. They never see the builder's reasoning, so they do not inherit
   its assumptions.
4. **Machine-check the architecture once; review judgement per module.**
   Layering, "Contracts depends on nothing", "no module reads another
   module's tables" are written once as architecture tests (fitness
   functions) in Phase 1. The architect agent then reviews only what a script
   cannot judge: aggregate boundaries, where an invariant lives, event shapes.
5. **Contracts first.** Every module's `Contracts` layer (integration events
   and public API interfaces) is built for all 20 modules before any module's
   internals. Downstream modules then build against real interfaces and
   stub the upstream behaviour.
6. **Environment first.** The local environment (database container, build
   and test scripts) exists from day 0, because §13.3 integration tests need
   a real database. Deployment is not the last step; it happens at the end of
   every wave.
7. **Bounded loops.** Every fix loop has a budget. When it runs out, the
   orchestrator stops that slice and escalates to the human instead of
   letting agents argue.
8. **State lives in files.** Agents hand over through files in `build/`,
   never through the conversation. Any session can resume from `build/`.
9. **Human gates at phase and wave boundaries**, not on every slice.

---

## 2. Roles

Agent definitions live in `.claude/agents/<name>.md`. Each brief below is the
contract; the agent file holds the full prompt.

| # | Agent | Writes | Reads | Must not |
|---|---|---|---|---|
| 0 | **Orchestrator** (main session) | `build/state.json`, `build/BUILD_LOG.md`, `HANDOVER.md` | everything in `build/` | write code or tests |
| 1 | `planner` | `build/plan/BC-NN.slices.md`, `build/questions.md` | package, stories, Context_Map | write code |
| 2 | `platform-engineer` (DevOps) | repo skeleton, `docker-compose.yml`, `scripts/*`, deploy | Foundations §1, §4, §7 | write domain code |
| 3 | `architect` | architecture tests (Phase 1), `build/reviews/*.arch.md` | Foundations, package, Context_Map, Event_Catalog, diff | edit production code |
| 4 | `test-designer` (QA) | acceptance + integration tests (red), `build/trace/BC-NN.md` | package §13–14, stories | write production code |
| 5 | `test-auditor` (QA review) | `build/reviews/*.tests.md` (the orchestrator then runs `gate.sh lock`) | tests, trace matrix, mutation report | write production code or tests |
| 6 | `builder` (coder, TDD) | production code, its own unit tests | package, slice plan, locked tests | edit locked tests or arch tests |
| 7 | `code-reviewer` | `build/reviews/*.code.md` only | diff, package, Foundations, gate output | edit code or tests |
| 8 | `integration-engineer` | cross-module tests in `tests/system/` | Event_Catalog, Context_Map, sagas | edit module internals |
| — | **runner** (not an agent) | `build/gates/*.log` | — | — |

The roles in the original brief map as follows: the *coding agent* is the
`builder`; the *review agent* is the `code-reviewer`; the *architect agent*
is the `architect`; the *QA agent* is the `test-designer`; the *QA review
agent* is the `test-auditor`; the *integration test agent* is the
`integration-engineer`; the *test-executing agent* is replaced by scripts;
the *DevOps agent* is the `platform-engineer` and moves to the start.

---

## 3. Layout

```
Agentic Setup/                 ← pipeline (run Claude Code here)
  BUILD_ORCHESTRATOR.md        ← this file
  .claude/agents/*.md          ← agent definitions

Agentic Setup/Project Setup/   ← PROJECT_ROOT (the thing being built)
  HANDOVER.md                  ← human-readable state (kept current by the orchestrator)
  Vault/                       ← inputs, read-only for every agent
  build/
    state.json                 ← machine-readable status of every phase, wave, BC and slice
    BUILD_LOG.md               ← one dated line per event
    questions.md               ← open questions for the human (blocking ones marked BLOCKING)
    plan/BC-NN.slices.md       ← slice plan per module
    trace/BC-NN.md             ← AC → test traceability matrix
    locks/tests.lock           ← SHA-256 of every locked test file
    reviews/BC-NN.S##.{code,arch,tests}.md
    gates/BC-NN.S##.<gate>.log
  src/ …                       ← per the declared stack (host, BuildingBlocks, Modules/<Name>/{Domain,Application,Infrastructure,Api,Contracts})
  tests/ …                     ← per module unit + integration; tests/architecture; tests/system
  scripts/
    gate.sh                    ← the single entry point for all gates (see §6)
  docker-compose.yml
```

---

## 4. Unit of work: the slice

A **slice** is one use case taken through every layer: one command or query
(from package §10), the domain behaviour it needs (§5–7), its persistence
(§11), its endpoint (§12) and the acceptance criteria it satisfies (§14.2).
§14.1 of every package is the worked example of a slice.

- A whole module is too big for one agent context and gives no early feedback.
- One story is the wrong cut: stories are written per SRS section, not per
  module (see `Vault/Stories/BC_Mapping.md`), and one story can span modules.
- The `planner` cuts each package into 4–10 slices. **Slice 0 of every module
  is always the domain core**: aggregates, value objects, domain services and
  the state machine, with no I/O. Later slices add one use case each.

---

## 5. Phases

### Phase 0 — Preflight (orchestrator + human)

1. Check `00-Shared-Foundations.md` §1. **If the Target Stack block is
   blank, stop and ask the human to fill it in.** Nothing else may start.
   The packages say the same thing.
2. Dispatch `planner` (one instance) to read every package's appendix of open
   questions and the Context_Map, and write `build/questions.md`, marking
   each question BLOCKING (cannot build the affected slice without an answer)
   or DEFAULTABLE (a sensible default is stated and recorded).
3. Write the wave plan into `build/state.json` (see §7).
4. **Human gate G0:** the human confirms the stack, answers BLOCKING
   questions or accepts deferring the affected slices, and approves the waves.

### Phase 1 — Foundation (run sequentially; each step depends on the last)

| Step | Agent | Output | Gate |
|---|---|---|---|
| 1.1 | `platform-engineer` | `git init` (the folder is not a repository yet; worktrees, per-step commits and wave merges all need git), solution skeleton with the 5-layer projects for one empty module, host (and the AI services skeleton if Foundations §1 keeps two deployables), `docker-compose.yml` (database), `scripts/gate.sh`, a health endpoint | `gate.sh build`; `docker compose up` and health check returns 200 |
| 1.2 | `architect` | architecture tests encoding Foundations §4 (dependency rule, Contracts depends on nothing, only Infrastructure references the ORM, modules see only other modules' Contracts) and §6.4 (no cross-schema foreign keys, checked on the migrations) | tests run and pass on the skeleton; a deliberately broken sample fails them |
| 1.3 | `test-designer` | tests for the shared kernel (Foundations §5) and for outbox, inbox and domain-event dispatch (§6.1–6.3) | tests are red for the right reason; `gate.sh lock KERNEL`. These test the kernel's **public behaviour** (what every module relies on), not its internals, so writing them first does not dictate the design. This is the one exception to the rule in 3.2. |
| 1.4 | `builder` | `BuildingBlocks` library: Entity, AggregateRoot, ValueObject, Result, Error, strongly typed ids, mediator pipeline, outbox relay, inbox guard | `gate.sh all` |
| 1.5 | `code-reviewer` + `architect` (parallel) | reviews | no blocking findings |

**Human gate G1:** the human looks at the kernel and the architecture tests.
Every later module copies these patterns, so mistakes here multiply by 20.

### Phase 2 — Contracts for all 20 modules

1. Dispatch `builder` per module, in parallel (up to 4 at once), to write
   only the `Contracts` layer: integration events from package §8.1 and the
   public API interface from §9.3.
2. `architect` cross-checks all 20 against `Vault/Stories/Event_Catalog.md`
   and each package's §9.1–9.2: every consumed event has exactly one
   publisher, names and payloads match, every called API is exposed by some
   module. Mismatches go to `build/questions.md`.
3. `gate.sh build arch`. There are no behaviour tests in this phase, because
   Contracts have no behaviour. The architect's cross-check
   (`build/reviews/contracts.arch.md`) is the quality gate.
4. **Event versioning policy.** The design decides it (Foundations §6.6):
   additive changes keep `v1`; a breaking change publishes `v2` alongside
   `v1`. The human confirms it at G2, before the contracts are locked, and
   the confirmation is recorded in `build/questions.md`.

### Phase 2b — Saga design (`Saga_Catalog.md` from the flows)

`Event_Catalog.md` ("How events compose into sagas (flows)") lists the 12
end-to-end flows of the Event Storming, FL-01 … FL-12. Each shows only the
events in order. No package owns a flow from end to end: each package owns
its own steps (package §7.2). Eleven flows cross a module boundary; FL-06
stays inside BC-07 and is covered by its own tests.

1. `architect` writes `build/design/Saga_Catalog.md`, using
   `Event_Catalog.md`, `Context_Map.md` and the packages' §8–9. For each
   saga it records: the trigger, the steps, which module owns each step
   (as an event handler in that module's package scope, or as a new
   process-manager module), choreography or orchestration, compensation for
   each failure, the timeout, and the end state.
2. For each step that no package owns, the saga catalog names the owning
   module. When the planner writes that module's slice plan in Phase 3.1, it
   includes those steps as slices marked `SAGA`. The test-designer writes its
   tests from the saga catalog, the same way as for package ACs.
3. **Human gate G2 also approves the saga catalog.** It is new design and
   was not handed over, so it needs a human sign-off. If the human prefers,
   it is copied into `Vault/Stories/Saga_Catalog.md` next to the event map.

**Human gate G2:** confirm or decide on any contract mismatch, the event
versioning policy and the saga catalog.

### Phase 3 — Modules, wave by wave

Waves come from the dependency order in §7. Modules in one wave are built in
parallel, **each in its own git worktree** (`isolation: "worktree"`), so they
cannot overwrite each other. Upstream modules that are not built yet are
replaced by stubs that implement their `Contracts` interfaces.

For each module, run the **module pipeline**:

```
planner ─► test-designer ─► test-auditor ─► [lock] ─► for each slice:
                                                        builder (TDD)
                                                          ─► gate.sh all
                                                          ─► code-reviewer ∥ architect
                                                          ─► fix loop (max 3)
                                                     ─► mutation gate ─► test-auditor
                                                     ─► module done
```

**3.1 Plan** — `planner` writes `build/plan/BC-NN.slices.md`: slices in
order, for each the commands/queries, domain elements, tables, endpoints,
ACs from §14.2 and test cases from §13 it covers, and the stubs it needs.

**3.2 Specify (red)** — `test-designer` writes, for the whole module:
- application-level acceptance tests for every AC in §14.2 and every case in
  §13.2, with ports replaced by test doubles;
- integration tests for every case in §13.3 (real database container);
- `build/trace/BC-NN.md`: each AC and each §13 case → test name(s); story
  ACs from `Vault/Stories/US-*.md` that the package does not cover are listed
  as **gaps**, not silently added.

Domain unit tests (§13.1) are **not** written here. They are the builder's TDD
inner loop. Writing them in advance would force a design on the builder.

**3.3 Audit the tests** — `test-auditor` checks, with fresh context:
- every AC and every §13 case has at least one test (trace matrix complete);
- every test **fails** now, and fails because the behaviour is missing
  (missing type, not-implemented, wrong result), not because of a broken
  fixture or a typo — it runs `gate.sh red BC-NN` and reads the output;
- tests assert observable behaviour (results, errors, events, rows), not
  internal calls, so they survive refactoring;
- error codes, HTTP statuses and event names match the package exactly.

Findings go back to `test-designer` (max 2 loops). Then the orchestrator runs
`gate.sh lock BC-NN`, which records the hashes in `build/locks/tests.lock`.

**3.4 Build, slice by slice** — `builder` gets one slice: the package, the
Foundations file, the slice plan, the locked tests for that slice. It works
**inside-out with TDD**: write a failing domain unit test → make it pass →
refactor; then the application handler until the slice's locked acceptance
tests pass; then persistence until the integration tests pass; then the
endpoint. It commits after each green step. It finishes by running
`gate.sh all BC-NN` and returning the gate summary.

**3.5 Gate** — the orchestrator runs `gate.sh all BC-NN` itself (it does not
trust the builder's copy). Fail → back to the builder with the log.

**3.6 Review (parallel, fresh context)**
- `code-reviewer`: correctness against the package (invariants enforced in
  the aggregate, `Result` instead of exceptions for expected failures, UTC,
  idempotent handlers, outbox in the same transaction), readability,
  test quality of the builder's own unit tests.
- `architect`: aggregate boundaries and invariants match §5–6; domain
  events match §8; ports match §9; nothing leaks across modules in ways the
  architecture tests cannot catch (e.g. sharing a DTO by copy-paste).

Each writes findings as `BLOCKING` / `SHOULD` / `NIT` with file and line.
Only `BLOCKING` findings start a fix loop.

**3.7 Fix loop** — builder fixes BLOCKING findings → gate → reviewers recheck
**only their own previous findings**. Budget: 3 review loops per slice. The
gate-failure loop has its own separate budget (§9). When a 4th loop would be
needed,
the orchestrator marks the slice `ESCALATED` in `state.json`, writes the
disagreement to `build/questions.md`, and moves on to the next independent
slice.

**3.8 Mutation gate (per module, after the last slice)** — `gate.sh mutation
BC-NN` runs mutation testing on Domain and Application. Threshold: ≥ 70%
mutation score (raise later). `test-auditor` reads the surviving mutants and
asks `test-designer` for the missing tests; the builder does not write them,
because the builder already believes its code is right. The test-designer
kills a mutant at application level where it can. Where only a domain test
can reach the mutant, the test-designer may write one, in a file named
`*.MutationTests.*` so it stays separate from the builder's TDD tests. This
is the real
"testing of the tests".

**3.9 Module done** when: all slices `DONE`, `gate.sh all` green, coverage
≥ 85% on Domain + Application, mutation threshold met, no open BLOCKING
findings, lock file unchanged, trace matrix has no uncovered AC.

### Phase 4 — Wave integration (after every wave)

1. Merge the wave's worktrees into the main branch, one at a time, running
   `gate.sh all` after each merge.
2. `integration-engineer` writes system tests in `tests/system/` for the
   flows that now have both ends built: each integration event from
   `Event_Catalog.md` published by one module and consumed by another
   (delivered through the real outbox relay and inbox), and each saga whose
   participants are all built. Saga tests come from the approved
   `build/design/Saga_Catalog.md` (Phase 2b): the happy path, and each
   compensation path, run through the real outbox and inbox.
3. `integration-engineer` replaces the stubs of modules that are now built
   with the real modules. It edits **only the host composition root**, then
   re-runs everything.
4. `platform-engineer` deploys the wave: `docker compose up --build`, runs
   migrations for every built module, runs the smoke script (health + one
   happy path per built module).
5. **Human gate G-wave:** the human sees the wave report (what was built,
   test counts, mutation scores, escalations, gaps) and approves the next wave.

### Phase 5 — Release candidate

1. `integration-engineer` writes end-to-end journeys from the stories (for
   example, FL-01 and FL-07: register job seeker → activate with OTP →
   complete Level-2 onboarding → upload CV → see ranked matching jobs →
   save a search → a new matching posting triggers an alert email).
2. `platform-engineer` does a clean deploy from an empty database and runs
   the full suite against it.
3. The orchestrator writes `build/RELEASE_REPORT.md`: per module, ACs covered,
   coverage, mutation score, open gaps, escalations, deferred slices.

---

## 6. Gates (`scripts/gate.sh`)

Written by the `platform-engineer` in step 1.1 for the declared stack. Each
subcommand exits non-zero on failure and writes a log to `build/gates/`.
Several subcommands may be given in one call (`gate.sh build arch`); they run
in order and stop at the first failure. Every run ends with a line
`GATE <name> <PASS|FAIL> exit=<code>`, which is the only thing the
orchestrator trusts.

| Command | Checks |
|---|---|
| `gate.sh build` | compiles, formatter and linter clean |
| `gate.sh unit [BC]` | domain + application unit tests |
| `gate.sh arch` | architecture tests (Phase 1.2) |
| `gate.sh integration [BC]` | integration tests against the database container |
| `gate.sh coverage [BC]` | ≥ 85% line coverage on Domain + Application |
| `gate.sh locked` | every hash in `build/locks/tests.lock` still matches; no locked test is skipped or ignored |
| `gate.sh red BC` | runs the module's new tests and expects them to **fail**; reports any that pass already (they test nothing) |
| `gate.sh lock BC\|KERNEL` | records hashes of the module's (or the shared kernel's) acceptance and integration tests |
| `gate.sh mutation BC` | mutation testing on Domain + Application |
| `gate.sh all [BC]` | build, arch, locked, unit, integration, coverage |
| `gate.sh smoke` | health and one happy path per deployed module |

---

## 7. Waves and dependency order

This order was derived on 2026-11-26 from the driven ports (§9.2) of every
package: a port whose adapter is another module's query API is a
**synchronous** dependency. Build a module only after its synchronous
dependencies are built. Event dependencies are handled by Contracts and stubs.
Modules whose stories are all *Should* (SRS SHOULD = Phase 2, design
README §2.4) go last.

| Wave | Modules (built in parallel, max 4) | Why here |
|---|---|---|
| 0 | Shared kernel (Phase 1) + Contracts for all 20 (Phase 2) | everything depends on these |
| 1 | BC-15 Identity & Access, BC-11 Skills & Occupation Taxonomy, BC-12 Activity Tracking | no synchronous calls to other modules; most modules call BC-15 or BC-11 |
| 2 | BC-04 Job Seeker Profile, BC-07 Job Posting, BC-05 Employer Account & Company Profile | call BC-15 and BC-11. Stubs: BC-04 → BC-03 parsed-resume query; BC-07 → BC-14 settings (`PublishingRulePort`, defaults from the design); BC-05 → BC-07 (same wave, stub until merged), BC-01, BC-02 |
| 3 | BC-03 Document Intelligence, BC-06 Employer Verification, BC-08 Job Search & Discovery, BC-14 Administration & Moderation | BC-03 calls BC-04, BC-07, BC-11; BC-06 calls BC-05; BC-08 calls BC-07; BC-14 calls BC-15, BC-04, BC-05, BC-07 and BC-06 (same wave, stub until merged) |
| 4 | BC-01 Matching, BC-02 Recommendation, BC-09 Partner Job Integration, BC-13 Labour Market Analytics | BC-01/BC-02 call BC-04 and BC-07; BC-09 calls BC-03, BC-11, BC-07 and BC-01 (same wave, stub); BC-13 calls BC-04, BC-07 (BC-10 stubbed) |
| 5 | BC-17 Notification, BC-18 Content & Help Center | BC-17 calls BC-04, BC-05, BC-15; BC-18 calls BC-04, BC-05. Built late so the events BC-17 turns into messages have real publishers |
| 6 | BC-10 Government Data Gateway, BC-16 Partner API Access, BC-19 Report Builder, BC-20 System Performance Monitoring | all their stories are *Should* (Phase 2). BC-10 calls BC-04; BC-19 calls BC-13. The human may defer this wave at G0 |

**Cycles.** BC-03 ↔ BC-04 (resume file and parsed-resume queries) and
BC-07 ↔ BC-14 (settings query and job posting query). In each cycle the
earlier module builds against a stub of the later module's `Contracts`
interface and is re-tested end to end in Phase 4 of the later module's wave.

**Two deployables.** BC-01, BC-02 and BC-03 belong to the AI services
deployable unless G0 decides otherwise (Foundations §1). They still follow
the same five layers, gates and waves.

### Contract check before the build, and known design gaps

The Vault generator cross-checked every consumed event (package §9.1)
against its publisher's package (§8.1) on 2026-11-26: 136 consumed events,
136 with a matching publisher, message type, consumer list and payload. The
result is in `Vault/Stories/Event_Catalog.md` ("Contract cross-check"). The
architect re-runs the check against the built `Contracts` in Phase 2.

These gaps come from the design itself (design README §7 and the hotspots in
each package's appendix). The planner records each in `build/questions.md`
in Phase 0, and the human decides them at G0 or G2. **None of them may be
silently "fixed" by a builder.**

1. **HS-01: there is no Job Application context.** Applications and hires
   are not designed, so they are not built. BC-01, BC-12, BC-13 and BC-20
   keep a port for them. Default: defer; a new package is needed to add it.
2. **HS-09 and HS-10: ubiquitous-language gaps.** "Shortlist" has three
   meanings, and job statuses lack *suspended* and *removed*. The designs
   pick names and mark them **Assumption** (for example the `TakenDown`
   status in BC-07). Confirm or change them.
3. **HS-03: can an unverified employer publish?** BC-07 has a setting that
   is off by default. Confirm the default.
4. **Adopted products.** Generic modules (BC-15 … BC-20) build only their
   thin in-house part (package §16). Confirm the scope at G0.

Rule for G2: **the publisher's package is the source of truth** for names and
payloads, unless the human decides otherwise. Consumers adapt. Where a
consumer needs a field the publisher does not send, either the publisher's
contract is extended (additive) or the consumer calls the publisher's API.

---

## 8. Orchestrator loop

```
read build/state.json (create it in Phase 0 if missing)
loop:
  next = first item whose dependencies are DONE and status is TODO
  if next is a human gate: write the gate report, ask the human, stop
  dispatch the agent(s) for next  — parallel where §5 says so, max 4 at once
  when an agent returns:
     run the gate the step names (never trust the agent's own report)
     update state.json, append to BUILD_LOG.md
     on failure: re-dispatch with the gate log, decrement the loop budget
     on budget exhausted: mark ESCALATED, add to questions.md, continue elsewhere
  after each wave: update HANDOVER.md
```

### Brief template for every dispatch

Each agent gets a **minimal brief**, not the conversation:

```
ROLE: <agent name>  (definition: .claude/agents/<name>.md at the Agentic Setup folder)
PROJECT_ROOT: /home/robiulhasannowshad/firstmate/projects/agentic_software_engineer_bootcamp/Agentic Setup/Project Setup   (all paths below are relative to it)
TARGET: BC-NN <name>, slice S## <title>          (or: phase step)
READ:   Vault/Handover_Packages/00-Shared-Foundations.md
        Vault/Handover_Packages/BC-NN-*.md  §<sections>
        build/plan/BC-NN.slices.md  (slice S##)
        <locked tests, diff, gate log, previous findings — as relevant>
WRITE:  <exact paths>
DECIDED: <stack; answers from questions.md that apply; stubs to use>
DONE WHEN: <the gate command that must pass>
RETURN: ≤ 200 words — what changed (files), gate command + exit code, anything blocked
```

### Status values in `state.json`

`TODO` → `IN_PROGRESS` → `REVIEW` → `DONE`, or `BLOCKED` (waiting for a
human answer) or `ESCALATED` (loop budget exhausted).

---

## 9. Budgets and stop rules

| Loop | Budget | On exhaustion |
|---|---|---|
| test-designer ↔ test-auditor | 2 | escalate |
| builder ↔ gate (same failure), per slice | 3, separate from the review budget | escalate with the log |
| builder ↔ reviewers | 3 | escalate with both sides' arguments |
| mutation fix | 2 | record the score, escalate if < threshold |
| parallel agents | 4 at once | queue |

Stop the whole build and ask the human when: the Target Stack is blank;
an architecture test needs changing (only the human may approve that); a
locked test is wrong (only the human may unlock, with `gate.sh lock` re-run
and the reason logged); two modules disagree about a contract.

---

## 10. What the human decides

- The Target Stack (Phase 0).
- BLOCKING open questions from the package appendices.
- Contract mismatches between modules (Phase 2).
- Unlocking a test or changing an architecture rule.
- Escalated slices.
- Each wave gate.

---

## 11. Starting and resuming

- **Start:** "Read `BUILD_ORCHESTRATOR.md` and run the build." The orchestrator
  begins at Phase 0.
- **Resume:** the orchestrator reads `build/state.json` and `BUILD_LOG.md`,
  re-runs `gate.sh all` to confirm the recorded state is true, and continues
  from the first non-`DONE` item.
- **Partial run:** "Run Phase 3 for BC-08 only" — allowed if its dependencies
  are `DONE` or stubbed.
