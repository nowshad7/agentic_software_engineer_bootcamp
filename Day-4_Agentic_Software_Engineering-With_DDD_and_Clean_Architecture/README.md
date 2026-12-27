# Day 4: Agentic Software Engineering With DDD and Clean Architecture

Sunday, Nov 29, 2026.
Goal for the day: "I can use AI to build within architecture and domain limits."

The day builds on the design from [Day 2](../Day-2_Domain-Driven_Design_Foundations/README.md) and [Day 3](../Day-3_Clean_Architecture_DDD-Practical_System_Design/README.md): the [DDD overview](../Day-2_Domain-Driven_Design_Foundations/DDD_Overview.md) gives the bounded contexts and aggregates that the agents must respect.

## Modules (from the course overview)

1. Agentic engineering workflow
2. Writing good implementation specifications
3. Reviewing AI outputs architecturally
4. Agentic iterative delivery

Hands-on lab: run a mini AI-native delivery cycle.

## Material in this folder

| Path | What it is |
|---|---|
| `Agentic_Setup/README.md` | What the pipeline is, how to regenerate its Vault and how to start a build. |
| `Agentic_Setup/BUILD_ORCHESTRATOR.md` | The orchestrator's playbook: roles, phases, gates, the loop and the budgets. |
| `Agentic_Setup/.claude/agents/` | The 8 agent definitions the orchestrator dispatches. |
| `Agentic_Setup/vault-generator/` | `generate_vault.py` builds the pipeline's inputs (the Vault) from the Day 3 design. |

## What was learned

### Part 1: Agentic orchestration

- An agent is a model in a loop with tools: gather context, plan, act through a tool, observe the result (see [Day 1, Part 3](../Day-1_Paradigm_Shift-From_Coding_to_System_Thinking/README.md)).
- **Orchestration** sits above single agents. One session, the **orchestrator**, plans the work, dispatches specialised sub-agents, reads their reports and the gate results, updates the build state and asks the human for decisions. It never writes production code or tests itself.
- The pipeline follows nine principles (`BUILD_ORCHESTRATOR.md` §1). These shape its flow:
  - **Gates are scripts, not agents.** An LLM that says "all tests pass" is not evidence; a script's exit code is.
  - **The builder never marks its own work.** Acceptance tests are written by a different agent before the code, then locked by hash.
  - **Fresh context per role.** Reviewers see the diff, the package and the gate output, not the builder's reasoning.
  - **State lives in files.** Agents hand over through files in `build/`, so any session can resume.
  - **Bounded loops.** Every fix loop has a budget. When it runs out, the slice escalates to a human.

### Part 2: The roles

| Role | Writes | Must not |
|---|---|---|
| Orchestrator (the main session) | `build/state.json`, `build/BUILD_LOG.md`, `HANDOVER.md` | write code or tests |
| `planner` | slice plans and open questions | write code |
| `platform-engineer` | repository skeleton, `docker-compose.yml`, `scripts/gate.sh`, deployment | write domain code |
| `architect` | architecture tests and architecture reviews | edit production code |
| `test-designer` | acceptance and integration tests, written to fail first | write production code |
| `test-auditor` | reviews of the tests | write production code or tests |
| `builder` | production code and its own unit tests, test-first | edit locked tests or architecture tests |
| `code-reviewer` | code reviews only | edit code or tests |
| `integration-engineer` | cross-module system tests | edit module internals |

A runner, which is not an agent, runs the gate scripts and writes their logs.

### Part 3: The agent flow

Each arrow below is a handover through a file in `build/`, not through the conversation.

```text
Phase 0   Preflight         orchestrator and human    stack, open questions, wave plan        gate G0
Phase 1   Foundation        one step after another    shared kernel, architecture tests       gate G1
Phase 2   Contracts         builder per module        interfaces for all 20 modules           gate G2
Phase 2b  Saga catalog      architect                 end-to-end flows as sagas               gate G2
Phase 3   Modules           waves, up to 4 at once
            per module:     planner -> test-designer -> test-auditor -> gate.sh lock
            per slice:      builder (test-first) -> gate.sh all -> code-reviewer and architect
                            -> fix loop, max 3 -> next slice
            after slices:   mutation gate (at least 70%) -> test-auditor -> module done
Phase 4   Wave integration  integration-engineer and platform-engineer      gate G-wave
Phase 5   Release           end-to-end journeys, clean deploy from an empty database
```

Inside Phase 3, the tests come first:

- The **test-designer** writes acceptance and integration tests for the whole module before any production code exists.
- The **test-auditor** checks that every test fails, and fails because the behaviour is missing, not because of a typo. The orchestrator then locks the tests by hash.
- The **builder** works one slice at a time, inside out: a failing domain test first, then the application handler, then persistence, then the endpoint.
- The **orchestrator** runs `gate.sh all` itself. It does not trust the builder's copy of the result.
- The **code-reviewer** and the **architect** review in parallel. Only BLOCKING findings start a fix loop.
- For the mutation gate, the **test-auditor** reads the mutants the tests let through, and the **test-designer** writes the missing tests. The builder does not, because it already believes its code is right.

### Part 4: Gates, budgets and human decisions

- The gates are the subcommands of `scripts/gate.sh`: `build`, `unit`, `arch`, `integration`, `coverage` (at least 85% line coverage on Domain and Application), `locked`, `red`, `lock`, `mutation`, `all` and `smoke`. The orchestrator trusts only the final line of each run: `GATE <name> PASS|FAIL exit=<code>`.
- The budgets are the limits on every loop: 2 rounds between test-designer and test-auditor, 3 between the builder and a failing gate, 3 between the builder and the reviewers, 2 for mutation fixes, and at most 4 agents at once.
- The human decides at G0 (the stack, the blocking questions and the wave plan), at G1 (the shared kernel and the architecture tests), at G2 (contract mismatches, the event versioning policy and the saga catalog), after each wave, and whenever a locked test or an architecture rule must change.

### Part 5: The four modules in the pipeline

| Module | Where it shows in the pipeline |
|---|---|
| 1. Agentic engineering workflow | The roles and the orchestrator loop (`BUILD_ORCHESTRATOR.md` §2 and §8). |
| 2. Writing good implementation specifications | The Vault's handover packages and stories, the slice plan, and the brief every agent gets (§8). |
| 3. Reviewing AI outputs architecturally | The architecture tests, written once in Phase 1; the architect and code-reviewer on every slice (§3.6). |
| 4. Agentic iterative delivery | Slices, fix loops, waves and wave integration (§4, §7 and Phase 4). |

## Hands-on

Run a mini AI-native delivery cycle. A small path that uses this pipeline: take one slice of one module from its plan through the builder, the gate and the reviewers, as the Phase 3 loop above describes.

## Teaching order for the next batch

1. **Agentic engineering workflow:** the roles, then the orchestrator loop (`BUILD_ORCHESTRATOR.md` §2 and §8).
2. **Implementation specifications:** the Day 3 design, the Vault packages and the brief template (§8).
3. **Architectural review:** the architecture tests in Phase 1, then the reviews on each slice (§3.6).
4. **Iterative delivery:** one slice through the module pipeline, then one wave (§5 and Phases 3 and 4).
5. **Hands-on:** a mini AI-native delivery cycle.
