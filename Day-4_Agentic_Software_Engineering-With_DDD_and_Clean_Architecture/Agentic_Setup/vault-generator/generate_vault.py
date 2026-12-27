"""Generate the build pipeline's Vault from the Day 3 design material.

Reads (unchanged): ../../Day-3_Clean_Architecture_DDD-Practical_System_Design/
  04_Technical_Design/README.md and */Technical Design.md, 01_Context_Map/Bounded Contexts.md,
  03_Event_Storming/Event Storming.md, 02_User_Stories/**.
Writes: Project Setup/Vault/Handover_Packages/ and Project Setup/Vault/Stories/.

Run from the Agentic Setup folder:  python3 -I vault-generator/generate_vault.py
Re-run it whenever the Day 3 material changes; it overwrites the generated files.
"""

import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DAY3 = ROOT.parent.parent / "Day-3_Clean_Architecture_DDD-Practical_System_Design"
DESIGNS = DAY3 / "04_Technical_Design"
STORIES = DAY3 / "02_User_Stories"
VAULT = ROOT / "Project Setup" / "Vault"
PACKAGES = VAULT / "Handover_Packages"
VAULT_STORIES = VAULT / "Stories"
TEMPLATE = Path(__file__).resolve().parent / "foundations_template.md"

COMMON_CODES = {
    "400": "E-BAD-REQUEST", "401": "E-UNAUTHENTICATED", "403": "E-FORBIDDEN",
    "404": "E-NOT-FOUND", "409": "E-CONFLICT", "410": "E-GONE",
    "412": "E-VERSION-CONFLICT", "413": "E-PAYLOAD-TOO-LARGE",
    "415": "E-UNSUPPORTED-MEDIA-TYPE", "422": "E-VALIDATION", "423": "E-LOCKED",
    "429": "E-TOO-MANY-REQUESTS",
}

# Hand-picked full codes where the slug of the design's wording reads badly, or where
# the design itself defines the code (Partner Job Integration §3, FR-27).
# Key: (module slug, endpoint "METHOD path", status). Value: the exact Error.Code.
CODE_OVERRIDES = {
    ("job-posting", "POST /{jobPostingId}/publish", "422"): "E-JOB-POSTING-INCOMPLETE",
    ("job-posting", "POST /{jobPostingId}/publish", "403"): "E-JOB-POSTING-EMPLOYER-NOT-VERIFIED",
    ("job-posting", "PATCH /{jobPostingId}", "409"): "E-JOB-POSTING-NOT-EDITABLE",
    ("job-posting", "POST /{jobPostingId}/extend-deadline", "422"): "E-JOB-POSTING-DEADLINE-NOT-LATER",
    ("job-posting", "POST /{jobPostingId}/renew", "409"): "E-JOB-POSTING-NOT-EXPIRED",
    ("matching", "PUT /configuration/factor-weights", "422"): "E-MATCHING-WEIGHTS-NOT-SUM-ONE",
    ("matching", "PUT /configuration/minimum-match-threshold", "422"): "E-MATCHING-THRESHOLD-OUT-OF-RANGE",
    ("recommendation", "PUT /job-postings/{jobPostingId}/qualification-threshold", "422"):
        "E-RECOMMENDATION-QUALIFICATION-THRESHOLD-INVALID",
    ("government-data-gateway", "POST /identity-verifications", "422"): "E-GOVERNMENT-DATA-GATEWAY-NO-CONSENT",
    ("job-search", "POST /interested-list", "401"): "E-UNAUTHENTICATED",
    ("job-search", "POST /saved-searches", "401"): "E-UNAUTHENTICATED",
    ("partner-api-access", "POST /clients", "409"): "E-PARTNER-API-ACCESS-NOT-APPROVED-FOR-PRODUCTION",
    ("partner-job-integration", "POST /jobs", "409"): "DUPLICATE",
    ("partner-job-integration", "POST /jobs", "422"): "VALIDATION_FAILED",
    ("partner-job-integration", "POST /jobs", "423"): "LOCKED_BY_MODERATION",
    ("partner-job-integration", "PATCH /jobs/{jobId}", "404"): "UNKNOWN_JOB_ID",
    ("partner-job-integration", "PATCH /jobs/{jobId}", "422"): "VALIDATION_FAILED",
    ("partner-job-integration", "PATCH /jobs/{jobId}", "423"): "LOCKED_BY_MODERATION",
}


# ---------------------------------------------------------------- markdown helpers

def read(path):
    return path.read_text(encoding="utf-8")


def heading_block(text, pattern, level):
    """Body under the first heading of `level` whose title matches `pattern`,
    up to the next heading of the same or a higher level."""
    lines = text.splitlines()
    out, inside, fence = [], False, False
    for line in lines:
        if line.startswith("```"):
            fence = not fence
        match = None if fence else re.match(r"^(#{1,6}) (.*)$", line)
        if match and inside and len(match.group(1)) <= level:
            break
        if inside:
            out.append(line)
        elif match and len(match.group(1)) == level and re.match(pattern, match.group(2)):
            inside = True
    if not inside:
        raise ValueError(f"heading not found: {'#' * level} {pattern}")
    return "\n".join(out).strip("\n")


def bold_block(text, title):
    """Body after a bold paragraph title such as **Ports (driven).** up to the next
    bold title or heading. Returns '' when the title is absent."""
    lines = text.splitlines()
    out, inside = [], False
    for line in lines:
        # A title may carry text on its own line ("**REST endpoints.** Base path ..."); keep that text.
        if inside and (re.match(r"^\*\*[^*]+\*\*", line) or line.startswith("#")):
            break
        if inside:
            out.append(line)
        elif line.strip().startswith(f"**{title}**"):
            inside = True
            rest = line.strip()[len(f"**{title}**"):].strip()
            if rest:
                out.append(rest)
    return "\n".join(out).strip("\n")


def table_rows(text):
    """Data rows of the first markdown table in `text`, as lists of stripped cells."""
    rows, started = [], False
    for line in text.splitlines():
        if line.startswith("|"):
            started = True
            cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
            if all(re.fullmatch(r":?-{3,}:?", cell) for cell in cells):
                continue
            rows.append(cells)
        elif started:
            break
    return rows[1:]  # drop the header row


def table_text(text):
    """The first markdown table in `text`, verbatim."""
    out, started = [], False
    for line in text.splitlines():
        if line.startswith("|"):
            started = True
            out.append(line)
        elif started:
            break
    return "\n".join(out)


def strip_markdown(text):
    return re.sub(r"\*\*|`", "", text).strip()


def demote(text, levels=1):
    """Push every heading in a copied block down so it nests under ours."""
    out, fence = [], False
    for line in text.splitlines():
        if line.startswith("```"):
            fence = not fence
        if not fence and re.match(r"^#{1,5} ", line):
            line = "#" * levels + line
        out.append(line)
    return "\n".join(out)


def fix_relative_links(text):
    """Links in the designs point at ../../02_User_Stories/<ctx>/US-...; in the Vault
    every story sits flat in Stories/. Design-to-design links become plain text."""
    text = re.sub(r"\]\((?:\.\./)+02_User_Stories/[^)]*?/(US-[^)]+)\)", r"](../Stories/\1)", text)
    text = re.sub(r"\[([^\]]+)\]\((?:\.\./)[^)]*Technical%20Design\.md[^)]*\)", r"\1", text)
    text = re.sub(r"\[([^\]]+)\]\(\.\./README\.md[^)]*\)", r"\1 (00-Shared-Foundations.md)", text)
    return text


def pascal(slug):
    return "".join(part.capitalize() for part in slug.split("-"))


# ---------------------------------------------------------------- source parsing

def load_modules(readme):
    index = table_rows(heading_block(readme, r"6\. Index", 2))
    slugs = {row[0]: (row[1].strip("`"), row[2].strip("`"))
             for row in table_rows(heading_block(readme, r"3\.1 Naming", 3))}
    modules = []
    for row in index:
        number, name, domain, kind = int(row[0]), row[1], row[2], row[3]
        slug, schema = slugs[name]
        modules.append({
            "number": number, "bc": f"BC-{number:02d}", "name": name, "domain": domain,
            "type": kind, "slug": slug, "schema": schema,
            "prefix": slug.upper(), "design": read(DESIGNS / name / "Technical Design.md"),
        })
    return modules


def parse_endpoints(section5):
    base = re.search(r"Base path `([^`]+)`", section5)
    endpoints, current = [], None
    for line in section5.splitlines():
        head = re.match(r"^- \*\*`([A-Z]+) ([^`]+)`\*\*", line)
        if head:
            current = {"method": head.group(1), "path": head.group(2), "fields": {}}
            endpoints.append(current)
            continue
        field = re.match(r"^\s+- ([A-Za-z]+): (.*)$", line)
        if current and field:
            current["fields"][field.group(1)] = field.group(2)
        elif line.startswith("**"):
            current = None
    return (base.group(1) if base else ""), endpoints


def parse_errors(module, endpoint):
    response = endpoint["fields"].get("Response", "")
    key = f"{endpoint['method']} {endpoint['path']}"
    errors = []
    for chunk in re.split(r",? or (?=`[45]\d\d)", response):
        statuses = re.findall(r"`([45]\d\d)(?: [A-Za-z ]+)?`", chunk)
        if not statuses:
            continue
        condition = re.sub(r"^.*`[45]\d\d(?: [A-Za-z ]+)?`", "", chunk).strip(" .,")
        condition = re.sub(r"^(with `errors\[\]`|or)$", "", condition).strip()
        for status in statuses:
            override = CODE_OVERRIDES.get((module["slug"], key, status))
            if override:
                code = override
            elif condition:
                words = re.sub(r"^(if|for|with|after|when)\s+", "", condition)
                words = re.sub(r"\b(the|a|an|is|are|of|to|it|on)\b", " ", words.lower())
                slug = "-".join(re.findall(r"[a-z0-9]+", words)[:5]).upper()
                code = f"E-{module['prefix']}-{slug}"
            else:
                code = COMMON_CODES.get(status, f"E-HTTP-{status}")
            errors.append({"endpoint": key, "status": status, "condition": condition or "-",
                           "code": code, "stories": endpoint["fields"].get("Story",
                           endpoint["fields"].get("Stories", ""))})
    return errors


def parse_invariants(section3):
    """Leaf bullets of the domain model section, each prefixed by its parent bullets."""
    invariants, stack, fence = [], [], False
    lines = section3.splitlines()
    bullets = []
    for line in lines:
        if line.startswith("```"):
            fence = not fence
            continue
        match = None if fence else re.match(r"^(\s*)- (.*)$", line)
        if match:
            bullets.append((len(match.group(1)), match.group(2).strip()))
    for position, (indent, text) in enumerate(bullets):
        while stack and stack[-1][0] >= indent:
            stack.pop()
        next_indent = bullets[position + 1][0] if position + 1 < len(bullets) else -1
        if next_indent > indent:
            stack.append((indent, strip_markdown(text).rstrip(":")))
            continue
        parents = " — ".join(parent for _, parent in stack)
        invariants.append(f"{parents}: {text}" if parents else text)
    return invariants


def parse_state_machines(section3):
    machines, current, fence = [], None, False
    for line in section3.splitlines():
        if line.startswith("```"):
            fence = not fence
            current = None
            continue
        if fence and line.strip().startswith("stateDiagram"):
            current = []
            machines.append(current)
            continue
        if current is not None:
            match = re.match(r"^\s*(\S+)\s*-->\s*(\S+)\s*(?::\s*(.+))?$", line)
            if match:
                current.append((match.group(1), match.group(2), (match.group(3) or "").strip()))
    return [machine for machine in machines if machine]


def parse_story(path):
    text = read(path)
    meta = {row[0]: row[1] for row in table_rows(text)}
    criteria = []
    body = heading_block(text, r"Acceptance Criteria", 2)
    for block in re.split(r"\n(?=\d+\. )", "\n" + body):
        block = block.strip()
        if not block:
            continue
        title = re.match(r"^\d+\. \*\*(.+?)\*\*", block)
        steps = [line.strip() for line in block.splitlines()[1:] if line.strip()]
        criteria.append({"title": title.group(1) if title else block.splitlines()[0],
                         "steps": steps})
    return {"id": meta["ID"], "title": meta["Title"], "context": meta["Bounded Context"],
            "priority": meta["Priority"], "srs": meta.get("SRS", ""), "actor": meta["Actor"],
            "file": path.name, "criteria": criteria}


# ---------------------------------------------------------------- package writer

def build_package(module, stories, context_map, callers):
    design = module["design"]
    sections = {number: heading_block(design, rf"{number}\. ", 2) for number in range(1, 11)}
    layers = sections[2]
    application = heading_block(layers, r"Application layer", 3)
    use_cases = table_rows(application)
    ports = bold_block(application, "Ports (driven).") or "No driven ports beyond the outbox are listed in the design."
    domain_layer = heading_block(layers, r"Domain layer", 3)
    base, endpoints = parse_endpoints(sections[5])
    published = table_rows(bold_block(sections[5], "Integration events published."))
    consumed_types = table_rows(bold_block(sections[5], "Integration events consumed."))
    owned = bold_block(sections[4], "Commands and the events they produce (owned events).")
    consumed = bold_block(sections[4], "Events consumed from other contexts.")
    policies = bold_block(sections[4], "Policies owned by this context.")
    flows = bold_block(sections[4], "End-to-end flows this context takes part in.")
    # Designs title their endpoint lists differently ("REST endpoints.", "Thin module REST endpoints.", ...).
    rest_titles = re.findall(r"^\*\*([^*]*REST endpoints[^*]*)\*\*", sections[5], re.M)
    rest = "\n\n".join(f"**{title}** {bold_block(sections[5], title)}" if len(rest_titles) > 1
                       else bold_block(sections[5], title) for title in rest_titles)
    errors = [error for endpoint in endpoints for error in parse_errors(module, endpoint)]
    for (slug, key, status) in CODE_OVERRIDES:
        if slug == module["slug"]:
            assert any(e["endpoint"] == key and e["status"] == status for e in errors), \
                f"stale code override {slug} {key} {status}"
    invariants = parse_invariants(sections[3])
    machines = parse_state_machines(sections[3])
    tables = [row[0].strip("`").split("`")[0] for row in table_rows(sections[6])]
    tables = [table for table in tables if not table.startswith("outbox_message")]
    bc, number = module["bc"], module["number"]
    tag = f"BC{number:02d}"

    out = []
    add = out.append
    add(f"---\ntitle: \"{bc} — {module['name']}\"\ntype: handover-package\nmodule: {bc}\n"
        f"slug: {module['slug']}\nschema: {module['schema']}\n"
        f"domain: \"{module['domain']}\"\ndomain_type: {module['type']}\n"
        f"generated_from: \"04_Technical_Design/{module['name']}/Technical Design.md\"\n---\n")
    add(f"# {bc} — {module['name']}\n")
    add(f"Handover package for the build pipeline. Sections marked _(design §n)_ are "
        f"copied unchanged from the Day 3 technical design of this context. Sections "
        f"marked _(build contract)_ are derived from it for the pipeline: error codes, "
        f"test cases, the worked slice and numbered acceptance criteria. Shared rules "
        f"are in `00-Shared-Foundations.md`.\n")
    add(fix_relative_links(design.split("## 1.")[0].split("\n", 1)[1].strip()) + "\n")

    add("## 1. Purpose and scope _(design §1)_\n")
    add(fix_relative_links(demote(sections[1], 1)) + "\n")

    add("## 2. Ubiquitous language _(Context Map)_\n")
    add(context_map + "\n")

    add("## 3. Relationships with other modules _(design §7)_\n")
    add(fix_relative_links(sections[7]) + "\n")
    if callers:
        add(f"**Called synchronously by** (from the other designs' driven ports): "
            f"{', '.join(callers)}.\n")

    add("## 4. Layers _(design §2)_\n")
    add(fix_relative_links(demote(sections[2], 1)) + "\n")

    add("## 5. Building blocks _(design §2, Domain layer)_\n")
    add(table_text(domain_layer) + "\n")

    add("## 6. Behaviours, invariants and state machine _(design §3)_\n")
    add(fix_relative_links(demote(sections[3], 1)) + "\n")

    add("## 7. Policies and flows _(design §4)_\n")
    add("### 7.1 Policies owned by this module\n")
    add((policies or "None.") + "\n")
    add("### 7.2 End-to-end flows this module takes part in\n")
    add((flows or "None.") + "\n")

    add("## 8. Domain events\n")
    add("### 8.1 Integration events published _(design §5)_\n")
    add((table_text(bold_block(sections[5], "Integration events published.")) or "None.") + "\n")
    add("### 8.2 All owned events, with command and trigger _(design §4)_\n")
    add((owned or "None.") + "\n")

    add("## 9. Contracts\n")
    add("### 9.1 Integration events consumed _(design §4 and §5)_\n")
    add((table_text(bold_block(sections[5], "Integration events consumed.")) or "None.") + "\n")
    add("**Reaction to each consumed event** _(design §4)_\n")
    add((consumed or "None.") + "\n")
    add("### 9.2 Driven ports _(design §2)_\n")
    add(ports + "\n")
    add(f"### 9.3 Public API interface `{pascal(module['slug'])}PublicApi` _(build contract)_\n")
    add("The in-process interface other modules call. It lives in this module's "
        "`Contracts` layer and exposes the query handlers below (design §2). Inside "
        "the monolith it is a Java interface; across deployables it is the REST "
        "endpoint named next to it.\n")
    queries = [name.strip("` ") for row in use_cases if row[1].lower().startswith("quer")
               for name in row[0].split(",")]
    system_gets = [f"`GET {base}{endpoint['path'].rstrip('/')}`" for endpoint in endpoints
                   if endpoint["method"] == "GET" and "System" in endpoint["fields"].get("Role", "")]
    add("| Query handler | Exposed as |\n|---|---|")
    for name in queries:
        method = name.replace("QueryHandler", "").replace("Handler", "")
        add(f"| `{name}` | `{method[0].lower() + method[1:]}(...)` |")
    if not queries:
        add("| _none listed_ | |")
    add("")
    if system_gets:
        add(f"REST endpoints for the `System` role: {', '.join(system_gets)}.\n")
    if callers:
        add(f"Known callers: {', '.join(callers)}.\n")

    add("## 10. Commands and queries _(design §2, Application layer)_\n")
    add(table_text(application) + "\n")

    add(f"## 11. Persistence _(design §6)_\n")
    add(sections[6] + "\n")

    add("## 12. HTTP API\n")
    add(f"### 12.1 Endpoints _(design §5)_\n")
    add((rest or "None.") + "\n")
    add("### 12.2 Error codes _(build contract)_\n")
    add("Each non-2xx response named in §12.1, with the exact `Error.Code` the "
        "`Result` carries. Common codes (401, 403, 404, 412, generic 422) are in "
        "Foundations §6.7 and apply to every endpoint as well. An illegal state "
        "transition returns `E-INVALID-STATE-TRANSITION` (409).\n")
    add("| Endpoint | HTTP | Code | When | Stories |\n|---|---|---|---|---|")
    for error in errors:
        add(f"| `{error['endpoint']}` | {error['status']} | `{error['code']}` | "
            f"{error['condition']} | {error['stories']} |")
    if not errors:
        add("| _none beyond the common codes_ | | | | |")
    add("")

    add("## 13. Test cases _(build contract)_\n")
    add("Derived from §6, §8–12. Ids are stable: the planner assigns each case to a "
        "slice and the tests carry the id.\n")
    add("### 13.1 Domain unit tests (builder, TDD)\n")
    case = 0
    for invariant in invariants:
        case += 1
        add(f"- **{bc}-D-{case:02d}** {invariant} — test the case that holds and the case that violates it.")
    for index, machine in enumerate(machines, 1):
        commands = {}
        states = set()
        for source, target, label in machine:
            states.update(state for state in (source, target) if state != "[*]")
            if source != "[*]" and label:
                command = re.sub(r"\s*\(.*\)$", "", label)
                commands.setdefault(command, set()).add(source)
        for source, target, label in machine:
            if "[*]" in (source, target):
                continue
            case += 1
            add(f"- **{bc}-D-{case:02d}** State machine {index}: `{source}` → `{target}` "
                f"on *{label or 'transition'}* is allowed.")
        for command, sources in commands.items():
            refused = sorted(states - sources)
            if refused:
                case += 1
                add(f"- **{bc}-D-{case:02d}** State machine {index}: *{command}* from "
                    f"{', '.join(f'`{state}`' for state in refused)} is refused with "
                    f"`E-INVALID-STATE-TRANSITION`.")
    if case == 0:
        add("- None derived; the builder writes domain tests from §6.")
    add("")

    add("### 13.2 Application tests (test-designer, locked)\n")
    case = 0
    for row in use_cases:
        if row[1].lower().startswith("quer"):
            for name in row[0].split(","):
                case += 1
                add(f"- **{bc}-A-{case:02d}** `{name.strip('` ')}` returns the data §12.1 "
                    f"describes and applies the role rules of §12.1.")
            continue
        case += 1
        emits = row[4] if len(row) > 4 else "-"
        add(f"- **{bc}-A-{case:02d}** `{row[0].strip('`')}` ({row[1]}) succeeds for valid "
            f"input and raises {emits}. Stories: {row[3] if len(row) > 3 else '-'}.")
    for error in errors:
        case += 1
        add(f"- **{bc}-A-{case:02d}** `{error['endpoint']}` use case returns `{error['code']}` "
            f"when {error['condition'] if error['condition'] != '-' else 'the request is invalid'}.")
    for row in table_rows(consumed):
        case += 1
        add(f"- **{bc}-A-{case:02d}** Reaction to {row[0]} {row[1]} (from {row[2]}): {row[3]}")
    add("")

    add("### 13.3 Integration tests (test-designer, locked; real database)\n")
    case = 1
    add(f"- **{bc}-I-01** Migrations create schema `{module['schema']}` with every table "
        f"of §11, including `outbox_message` and `inbox_message`, and no foreign key to "
        f"another schema.")
    for table in tables:
        case += 1
        add(f"- **{bc}-I-{case:02d}** Repository round-trip for `{table}` (including child "
            f"collections and json columns).")
    for row in published:
        case += 1
        add(f"- **{bc}-I-{case:02d}** {row[0]}: the outbox row `{row[1].strip('`')}` is written "
            f"in the same transaction as the state change; a rolled-back command writes none.")
    for row in consumed_types:
        case += 1
        add(f"- **{bc}-I-{case:02d}** Consuming {row[0]} (`{row[1].strip('`')}`) twice is a "
            f"no-op the second time (inbox).")
    for endpoint in endpoints:
        case += 1
        first = re.search(r"`?(\d{3})", endpoint["fields"].get("Response", "")) or None
        status = first.group(1) if first and first.group(1).startswith("2") else "200"
        add(f"- **{bc}-I-{case:02d}** `{endpoint['method']} {base}{endpoint['path'].rstrip('/')}` "
            f"happy path returns `{status}` through the running host.")
    add("")

    add("## 14. Worked slice and acceptance criteria\n")
    add("### 14.1 Worked vertical slice _(build contract)_\n")
    first_command = next((row for row in use_cases if not row[1].lower().startswith("quer")
                          and "reaction" not in row[1].lower()), use_cases[0] if use_cases else None)
    if first_command:
        stories_of = set(re.findall(r"US-\d+", first_command[3] if len(first_command) > 3 else ""))
        endpoint = next((e for e in endpoints if e["method"] == "POST" and stories_of &
                         set(re.findall(r"US-\d+", " ".join(e["fields"].values())))),
                        next((e for e in endpoints if e["method"] == "POST"), None))
        emitted = first_command[4] if len(first_command) > 4 else "-"
        event_ids = re.findall(r"EV-\d+", emitted)
        message = next((row[1] for row in published if event_ids and row[0].startswith(event_ids[0])), "-")
        add("This is the pattern every other slice of the module follows. The planner "
            "schedules it as S01, right after the domain core S00.\n")
        add(f"1. **Command** `{first_command[2] if len(first_command) > 2 else first_command[0]}` "
            f"handled by `{first_command[0].strip('`')}` (§10).")
        add("2. **Domain.** The handler loads or creates the aggregate (§5) and calls its "
            "behaviour; the aggregate enforces the invariants of §6 and returns `Result`.")
        add(f"3. **Event.** The aggregate raises {emitted}; the handler writes "
            f"{message} to the outbox in the same transaction (Foundations §6.2).")
        add(f"4. **Persistence.** Tables of §11 in schema `{module['schema']}`; migration in the "
            f"module's Infrastructure layer.")
        if endpoint:
            add(f"5. **Endpoint.** `{endpoint['method']} {base}{endpoint['path'].rstrip('/')}` — "
                f"{endpoint['fields'].get('Response', '')} Role: {endpoint['fields'].get('Role', '-')}")
        add(f"6. **Tests.** The acceptance criteria of {', '.join(sorted(stories_of)) or 'its stories'} "
            f"(§14.2), the matching §13.2 cases and the §13.3 cases for its tables, outbox row and endpoint.\n")
    else:
        add("The design lists no use cases.\n")

    add("### 14.2 Acceptance criteria _(user stories, numbered for the build)_\n")
    add("Each criterion is copied unchanged from its story file in `Vault/Stories/`. "
        "Must = SRS SHALL = Phase 1; Should = SRS SHOULD = Phase 2.\n")
    counter = 0
    for story in stories:
        add(f"#### {story['id']} {story['title']} — {story['priority']} ({story['actor']}; {story['srs']})\n")
        for position, criterion in enumerate(story["criteria"], 1):
            counter += 1
            story["ac_ids"].append(f"{bc}-AC-{counter:02d}")
            add(f"- **{bc}-AC-{counter:02d}** ({story['id']} AC {position}) **{criterion['title']}**")
            for step in criterion["steps"]:
                add(f"  {step}")
        add("")
    if counter == 0:
        add("No user stories name this context.\n")

    add("## 15. Non-functional concerns _(design §8)_\n")
    add(sections[8] + "\n")
    add("## 16. Build, buy or adopt _(design §9)_\n")
    add(sections[9] + "\n")
    add("## Appendix — teaching notes & open questions _(design §10)_\n")
    add(fix_relative_links(sections[10]) + "\n")
    return "\n".join(out), counter, published, consumed_types


# ---------------------------------------------------------------- catalog and stories

def build_event_catalog(modules, by_module, storming):
    publisher_of = {}
    for module in modules:
        for row in by_module[module["bc"]]["published"]:
            publisher_of[row[1].strip("`")] = (module, row)
    out = ["---\ntitle: Event Catalog\ntype: event-catalog\n---\n",
           "# Event Catalog\n",
           "Every integration event published by a module (package §8.1), with its "
           "consumers and payload, followed by a cross-check of what each consumer "
           "expects (package §9.1) against what the publisher sends. Generated from the "
           "20 technical designs. The envelope and versioning rule are in "
           "`Handover_Packages/00-Shared-Foundations.md` §6.6.\n",
           "## Integration events\n",
           "| Event | Message type | Publisher | Consumers | Payload (`data`) |",
           "|---|---|---|---|---|"]
    for module in modules:
        for row in by_module[module["bc"]]["published"]:
            out.append(f"| {row[0]} | {row[1]} | {module['bc']} {module['name']} | {row[2]} | {row[3]} |")
    out += ["", "## Contract cross-check (input for Phase 2)\n",
            "Each row is a consumer whose expectation does not match the publisher's "
            "package. The architect turns each into a decision in `build/questions.md`; "
            "the publisher's package is the source of truth unless the human decides "
            "otherwise (playbook §7).\n",
            "| # | Consumer | Event | Problem |", "|---|---|---|---|"]
    problems = 0
    for module in modules:
        for row in by_module[module["bc"]]["consumed"]:
            message_type = row[1].strip("`")
            found = publisher_of.get(message_type)
            problem = None
            if not found:
                problem = f"`{message_type}` is consumed, but no package publishes it (expected publisher: {row[2]})."
            else:
                publisher, published_row = found
                if publisher["name"] != row[2]:
                    problem = f"Consumer names the publisher {row[2]}, but {publisher['bc']} {publisher['name']} publishes it."
                elif module["name"] not in published_row[2]:
                    problem = f"{publisher['bc']} does not list {module['name']} among the consumers."
                elif strip_markdown(published_row[3]) != strip_markdown(row[3]) and \
                        not row[3].startswith(published_row[3][:20]):
                    problem = (f"Payload differs. Publisher: {published_row[3]}. "
                               f"Consumer expects: {row[3]}.")
            if problem:
                problems += 1
                out.append(f"| {problems} | {module['bc']} {module['name']} | {row[0]} | {problem} |")
    if problems == 0:
        out.append("| - | - | - | No mismatches found. |")
    out += ["", "## How events compose into sagas (flows)\n",
            "The Day 3 Event Storming's end-to-end flows. Phase 2b turns each flow "
            "that crosses a module boundary into a saga in `build/design/Saga_Catalog.md`.\n",
            heading_block(storming, r"7\. Event flows", 2), "",
            "## Open questions\n",
            "1. Hotspots from the Event Storming that touch events are listed in each "
            "package's appendix.",
            "2. **Event versioning policy.** Decided by the design (Foundations §6.6): "
            "additive changes keep `v1`; a breaking change publishes `v2` alongside `v1`. "
            "Confirm at gate G2.", ""]
    return "\n".join(out), problems


def main():
    readme = read(DESIGNS / "README.md")
    bounded = read(DAY3 / "01_Context_Map" / "Bounded Contexts.md")
    storming = read(DAY3 / "03_Event_Storming" / "Event Storming.md")
    modules = load_modules(readme)
    names = {module["name"] for module in modules}
    assert len(modules) == 20, f"expected 20 contexts, found {len(modules)}"

    stories = [parse_story(path) for path in sorted(STORIES.glob("*/US-*.md"))]
    for story in stories:
        story["ac_ids"] = []
        assert story["context"] in names, f"{story['id']}: unknown context {story['context']}"

    # Which modules call which, read from each design's driven-port adapters.
    callers = {module["name"]: [] for module in modules}
    for module in modules:
        ports = bold_block(heading_block(heading_block(module["design"], r"2\. ", 2),
                                         r"Application layer", 3), "Ports (driven).")
        for other in modules:
            if other is not module and other["name"] in ports:
                callers[other["name"]].append(f"{module['bc']} {module['name']}")

    if PACKAGES.exists():
        shutil.rmtree(PACKAGES)
    if VAULT_STORIES.exists():
        shutil.rmtree(VAULT_STORIES)
    PACKAGES.mkdir(parents=True)
    VAULT_STORIES.mkdir(parents=True)

    by_module, total_criteria = {}, 0
    for module in modules:
        own = sorted((s for s in stories if s["context"] == module["name"]),
                     key=lambda s: int(s["id"].split("-")[1]))
        context_map = heading_block(bounded, re.escape(module["name"]) + r"$", 4)
        text, count, published, consumed = build_package(module, own, context_map,
                                                         callers[module["name"]])
        total_criteria += count
        by_module[module["bc"]] = {"published": published, "consumed": consumed, "stories": own}
        missing = [n for n in list(range(1, 17)) if f"\n## {n}. " not in text]
        assert not missing and "## Appendix — teaching notes & open questions" in text, \
            f"{module['bc']}: missing sections {missing}"
        (PACKAGES / f"{module['bc']}-{module['slug']}.md").write_text(text, encoding="utf-8")

    expected = sum(len(story["criteria"]) for story in stories)
    assert total_criteria == expected, f"criteria placed {total_criteria} != {expected}"

    # Foundations.
    foundations = read(TEMPLATE)
    index = ["| Module | Bounded Context | Domain | Type | Slug | Schema | Package |",
             "|---|---|---|---|---|---|---|"]
    index += [f"| {m['bc']} | {m['name']} | {m['domain']} | {m['type']} | `{m['slug']}` | "
              f"`{m['schema']}` | `{m['bc']}-{m['slug']}.md` |" for m in modules]
    foundations = foundations.replace("{{MODULE_INDEX}}", "\n".join(index))

    def readme_section(match):
        key = match.group(1)
        if "." in key:
            return demote(heading_block(readme, re.escape(key) + r" ", 3), 1)
        return demote(heading_block(readme, re.escape(key) + r"\. ", 2), 1)

    foundations = re.sub(r"\{\{README:([\d.]+)\}\}", readme_section, foundations)
    assert "{{" not in foundations
    (PACKAGES / "00-Shared-Foundations.md").write_text(fix_relative_links(foundations), encoding="utf-8")

    # Stories, flat, with links rewritten.
    for path in sorted(STORIES.glob("*/US-*.md")):
        text = read(path)
        text = re.sub(r"\]\(\.\./[^)/]+/(US-[^)]+)\)", r"](\1)", text)
        text = text.replace("Story index: `../README.md`", "Story index: `Stories_Index.md`")
        (VAULT_STORIES / path.name).write_text(text, encoding="utf-8")
    index_text = read(STORIES / "README.md")
    index_text = re.sub(r"\]\([^)/]+/(US-[^)]+)\)", r"](\1)", index_text)
    (VAULT_STORIES / "Stories_Index.md").write_text(index_text, encoding="utf-8")

    # BC mapping.
    mapping = ["---\ntitle: Story to module mapping\ntype: bc-mapping\n---\n",
               "# Story to module mapping\n",
               "Each user story belongs to exactly one module (its Bounded Context field). "
               "The acceptance-criterion ids are the ones in that package's §14.2.\n",
               "| Story | Title | Module | Bounded Context | Priority | Phase | Acceptance criteria |",
               "|---|---|---|---|---|---|---|"]
    module_of = {m["name"]: m for m in modules}
    for story in sorted(stories, key=lambda s: int(s["id"].split("-")[1])):
        module = module_of[story["context"]]
        ids = story["ac_ids"]
        span = f"{ids[0]} … {ids[-1]}" if len(ids) > 1 else (ids[0] if ids else "-")
        phase = "1" if story["priority"] == "Must" else "2"
        mapping.append(f"| [{story['id']}]({story['file'].replace(' ', '%20')}) | {story['title']} | "
                       f"{module['bc']} | {story['context']} | {story['priority']} | {phase} | {span} |")
    (VAULT_STORIES / "BC_Mapping.md").write_text("\n".join(mapping) + "\n", encoding="utf-8")

    # Context map.
    header = ("---\ntitle: Context Map\ntype: context-map\n---\n\n"
              "> Copied unchanged from `Day-3_Clean_Architecture_DDD-Practical_System_Design/"
              "01_Context_Map/Bounded Contexts.md`. Module numbers for the build:\n\n"
              + "\n".join(f"> - {m['bc']} {m['name']}" for m in modules) + "\n\n")
    (VAULT_STORIES / "Context_Map.md").write_text(header + bounded, encoding="utf-8")

    catalog, problems = build_event_catalog(modules, by_module, storming)
    (VAULT_STORIES / "Event_Catalog.md").write_text(catalog, encoding="utf-8")

    print(f"packages: {len(modules)} + foundations; stories: {len(stories)}; "
          f"acceptance criteria: {total_criteria}; contract mismatches: {problems}")


if __name__ == "__main__":
    sys.exit(main())
