# 🏗️ Proposed Our Company Harness & Pipeline

> A concrete, buildable plan for **our** stack — the frontend app (Next.js frontend), the backend repo (NestJS backend), the shared schema lib (shared Zod/schema lib) — in a **mixed team** where devs own the harness and PMs use it. This is the "here's what we actually do" file.

---

## The target picture

```
   PM (CEO / product)                    DEVS (own & maintain)
   ─────────────────                     ──────────────────────
   /grill-me                             CLAUDE.md per repo
   /write-a-prd            ┌────────┐    guardrail hooks
   /to-tickets     ───────▶│ HARNESS│◀── PM pipeline skills
   /implement             │(the AI │    MCP: Jira, Figma, DB
   /review                │ Layer) │    reviewer subagents
                          └────────┘    CI + branch protection
        │                     │
        ▼                     ▼
   A clean PR ──────▶ dev reviews & merges ──────▶ prod
   (PM never touches main)
```

---

## Part A — What devs build (the harness)

### A1. `CLAUDE.md` in every repo (scoped)
One per repo, each < 200 lines, each with an owner. From our project memory we already know a lot of what goes in these:

- **the frontend app `CLAUDE.md`**: use DS components (`@/components/ds/common/`), DS text classes (never custom font sizes), `NEXT_PUBLIC_API_URL` conventions, port 3005, "always test on mobile", AgentChat is sensitive-read-before-touch.
- **the backend repo `CLAUDE.md`**: always inject `the shared logger service` (never NestJS `Logger`), use the shared schema lib schemas for DTOs (`createZodDto`), the the secrets manager env pattern, `rm -rf dist` before build.
- **the shared schema lib `CLAUDE.md`**: schema conventions, the local-override build steps.
- **Root/shared**: base branch is `staging` not `main`, PR hygiene rules (no CLAUDE.md/console.logs/localhost committed), commit/PR description preferences.

> 🎁 **We already have most of this written** — it's in the team's accumulated notes. Porting it into `CLAUDE.md` files is a fast win and instantly stops a whole class of repeated mistakes.

### A2. Guardrail hooks (the hard blockers) — see `03`
- `PreToolUse` deny: edit `.env` / the secrets manager secrets, `rm -rf`, push to `main`/`staging`, destructive SQL.
- `PostToolUse`: auto-run typecheck + tests + lint after edits.
- Copy starting scripts from [awesome-claude-code-toolkit `/hooks`](https://github.com/rohitg00/awesome-claude-code-toolkit) and [claude-code-hooks-mastery](https://github.com/disler/claude-code-hooks-mastery).

### A3. MCP connections
- **Jira/Kanban** → "implement ticket TICKET-XXX" pulls the ticket directly.
- **Figma** → design-fidelity for the frontend app UI work (we already use the Figma MCP — see the session's Figma tooling).
- **DB (read-only)** → agent understands the schema without prod write access.

### A4. PM pipeline skills
Copy & adapt from [mattpocock/skills](https://github.com/mattpocock/skills):
`/grill-me` → `/write-a-prd` → `/to-tickets` → `/red-green-refactor`. Adapt prompts to reference the shared schema lib schemas, DS components, and the staging-branch convention.

### A5. Reviewer subagent + CI backstop
- A fresh-context `code-reviewer` subagent runs on every diff.
- Confirm branch protection on `staging`/`main`: required green CI + required human review. **This is the final wall.**

### A6. Package it
Bundle A1–A5 into a `company-harness` plugin repo. PMs install with `/plugin marketplace add company/harness` + `/plugin install`. One update → whole team updated.

---

## Part B — What a PM does (the workflow)

```
STEP 1 · ALIGN      /grill-me
                    Agent interviews the PM until scope is unambiguous.

STEP 2 · SPEC       /write-a-prd
                    Agent writes the PRD. PM reviews it in plain English.

STEP 3 · SLICE      /to-tickets
                    PRD → vertical-slice tickets (each crosses schema→API→UI,
                    thin but complete), with blocking order. Synced to Jira.

STEP 4 · BUILD      Agent implements ONE ticket at a time in a worktree/branch.
                    Fresh context per ticket. Hooks auto-run tests after edits.

STEP 5 · VERIFY     Reviewer subagent checks the diff. Tests must be green.

STEP 6 · PR         Agent opens a PR against staging. Dev reviews & merges.
                    ⛔ PM never touches main. Worst case = a PR that doesn't merge.
```

**Right-sizing rule (from Ralph):** each ticket must fit one context window.
- ✅ "Add `duration` column + migration + admin field"
- ❌ "Build the whole notifications system" → decompose first.

---

## Part C — Rollout plan (the ratchet, don't boil the ocean)

### Phase 0 — This week (post-meeting)
- Assign owners (see table below + board).
- Pick **one pilot repo** — recommend **the frontend app** (most PM-visible, UI-heavy, design-fidelity showcases the Figma MCP).
- Pick **one pilot PM**.

### Phase 1 — Minimum viable harness (week 1–2)
- Write the frontend app `CLAUDE.md` from existing team notes.
- Add the 4–5 critical `PreToolUse` blocker hooks.
- Confirm branch protection is enforced.
- Wire Jira + Figma MCP.

### Phase 2 — PM pipeline (week 2–3)
- Install `grill-me` / `write-a-prd` / `to-tickets`, adapt prompts.
- Pilot PM builds **one small real feature** end-to-end. Devs watch, don't touch.

### Phase 3 — Grow via the ratchet (ongoing)
- Every mistake the pilot surfaces → a new `CLAUDE.md` rule or hook.
- Every repeated playbook → a skill.
- Once stable on the frontend app → replicate to the backend repo & the shared schema lib.
- Consider the Ralph loop for hands-off overnight builds once tickets are reliably well-scoped.

---

## Part D — Ownership (fill the board "Owner" column)

| Deliverable | Suggested owner | Effort |
|---|---|---|
| the frontend app `CLAUDE.md` | the frontend app owner (the repo owner) | S — mostly porting existing notes |
| the backend repo `CLAUDE.md` | Backend owner | S |
| the shared schema lib `CLAUDE.md` | Whoever owns the shared schema lib | S |
| Guardrail hooks (blockers + test gates) | 1 senior/security-minded dev | M |
| PM pipeline skills (grill→tickets) | 1 dev + pilot PM pairing | M |
| MCP setup (Jira, Figma, DB read-only) | Infra owner | M |
| Reviewer subagent + verify CI backstop | Backend/infra dev | S–M |
| Package `company-harness` plugin | Dev champion | S |
| Onboard pilot PM + write "PM playbook" | Dev champion | M |

*(Effort: S = <½ day, M = 1–2 days)*

---

## Part E — Metrics (how we know it worked)

Tie back to the board step 1's "how do we measure success":
- **# of PM-authored PRs merged** without dev rework.
- **# of bugs introduced by PM work reaching staging/prod** → target: near zero (guardrails hold).
- **Dev time spent cleaning up after PMs** → should drop toward zero.
- **Time from idea → merged PR** for a PM-driven feature.
- **# of `CLAUDE.md` rules / hooks added** (the ratchet compounding = the system getting safer).

---

## Open items to confirm before/at the meeting
1. Do we already have branch protection + required CI on `staging`/`main`? (If not — that's Layer 6, do it first.)
2. Which PM pilots first, on which feature?
3. Do we want a **separate `company-harness` repo** or harness files committed into each product repo? (Recommend: per-repo `CLAUDE.md` + a shared plugin repo for skills/hooks.)
4. Figma-to-code fidelity quality on the frontend app — worth a quick spike to validate before promising it.

---

*See `00-MEETING-BRIEF.md` for the one-page summary to open live in the meeting.*
