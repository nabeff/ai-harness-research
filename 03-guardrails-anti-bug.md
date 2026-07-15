# 🛡️ Guardrails — How We Stop Non-Devs Breaking Prod

> This is the heart of the whole project. The planning board's step 1 asks *"what can go wrong?"* — this file answers it, and gives the mechanical defense for each. **The rule: safety must be mechanical, never "please be careful."**

---

## The golden rule (repeat it in the meeting)

> ### A prompt rule is a _request_. A hook is a _guarantee_.

Anthropic states this directly: an instruction like *"never edit `.env`"* in `CLAUDE.md` "is a request, not a guarantee. A `PreToolUse` hook that blocks the edit is enforcement." The model **will** ignore prompt rules under context pressure, in long sessions, or via prompt injection.

**Therefore: every "must never happen" belongs in a hook or a CI gate.**

---

## The layered defense (defense in depth)

```
PM types a request
       │
       ▼
┌──────────────────────────┐
│ LAYER 1 — Permissions    │  Agent can only touch allowed paths/tools
└──────────────────────────┘
       │
       ▼
┌──────────────────────────┐
│ LAYER 2 — PreToolUse hook│  Block dangerous actions BEFORE they run
└──────────────────────────┘   (rm -rf, edit .env, push to main, DROP TABLE)
       │
       ▼
┌──────────────────────────┐
│ LAYER 3 — Worktree/branch│  Agent works in an ISOLATED copy — never on main
└──────────────────────────┘
       │
       ▼
┌──────────────────────────┐
│ LAYER 4 — PostToolUse    │  Auto-run tests + typecheck + lint after every edit
└──────────────────────────┘
       │
       ▼
┌──────────────────────────┐
│ LAYER 5 — Reviewer agent │  Fresh-context subagent reviews the diff for bugs
└──────────────────────────┘
       │
       ▼
┌──────────────────────────┐
│ LAYER 6 — CI + branch    │  GitHub required checks + required PR review
│           protection     │  PM's code CANNOT reach prod without green CI + dev approval
└──────────────────────────┘
```

**Even if a PM does something wild, they hit a wall at every layer.** The last layer (branch protection + required review) means the worst case is "a PR that doesn't merge" — not "prod is down."

---

## Layer-by-layer: what to build

### Layer 1 — Permissions (allow-list)
Restrict which tools and paths the agent can touch. A PM's agent shouldn't have raw shell + prod DB creds. Configure in `settings.json`.

### Layer 2 — `PreToolUse` hooks (the hard blockers)
The non-negotiables. A hook reads the pending command and returns **deny** (exit code 2). Anthropic ships a working `rm -rf` blocker example. Build blockers for:
- ❌ Editing `.env` / secrets files
- ❌ `rm -rf`, `sudo`, destructive shell
- ❌ `git push` to `main` / `staging` / prod branches
- ❌ Destructive SQL (`DROP`, `TRUNCATE`, `DELETE` without `WHERE`)
- ❌ Touching infra/deploy config

> Reference: [Anthropic Hooks docs](https://code.claude.com/docs/en/hooks) · [claude-code-hooks-mastery](https://github.com/disler/claude-code-hooks-mastery) · [rulebricks/claude-code-guardrails](https://github.com/rulebricks/claude-code-guardrails) for a centralized allow/deny/ask policy API.

### Layer 3 — Worktree / branch isolation
The PM's agent runs in a **git worktree** (`claude --worktree`) or at least a dedicated feature branch — never directly on `main`. Its changes are physically isolated until a PR. This is sandboxing.

### Layer 4 — `PostToolUse` hooks (auto-verify)
After **every** edit, automatically run typecheck + tests + lint. If red, the agent sees the failure and fixes it before moving on. **This is the ratchet that keeps quality from decaying** across a long session (the Ralph loop's core insight).

### Layer 5 — Fresh-context reviewer subagent
The agent that wrote the code is "in the dumb zone" and misses its own bugs (Matt Pocock). A **separate reviewer subagent** with clean context reviews the diff before the PR. Copy a `code-reviewer` subagent from the toolkit.

### Layer 6 — CI gates + branch protection (the final wall)
GitHub/GitLab branch protection: `main` requires (a) green required status checks and (b) a human dev's approving review. **This is the ultimate backstop** — no matter what the agent or PM does, code cannot reach prod without passing CI *and* a dev clicking approve. We likely already have this; make sure it's enforced.

---

## "The ratchet: every mistake becomes a rule"

This phrase from the planning board is a real, documented methodology. **Don't configure everything up front — grow the harness from real mistakes.** Anthropic's trigger table:

| When this happens… | Do this |
|---|---|
| Agent gets a convention wrong **twice** | Add one line to `CLAUDE.md` |
| You keep typing the **same prompt** | Save it as a Skill |
| You paste the **same playbook a 3rd time** | Capture it as a Skill |
| Something must happen **every time, no asking** | Write a Hook |

> *"A repeated mistake or recurring review comment is a `CLAUDE.md` edit, not a one-off correction in chat."* — Anthropic

**Practical effect:** the harness gets safer and smarter automatically. Each bug the PMs would have created becomes a permanent rule that prevents that whole *class* of bug forever. The system compounds.

> Source: [Anthropic — Build your setup over time](https://code.claude.com/docs/en/features-overview)

---

## What "safe for a non-technical person" actually means

| Fear | Mechanical defense |
|---|---|
| "They'll push broken code to prod" | Branch protection + required CI + required dev review (Layer 6) |
| "They'll delete something important" | `PreToolUse` deny on destructive commands (Layer 2) |
| "They'll leak a secret" | Block `.env` edits + secret-scanning hook (Layers 2 & 4) |
| "They'll wreck the database" | Read-only DB access + block destructive SQL (Layers 1 & 2) |
| "The code will be buggy" | Auto-tests + fresh-eyes reviewer agent (Layers 4 & 5) |
| "They'll drift from our conventions" | `CLAUDE.md` + the ratchet (grows over time) |

**The PM never has to be careful. The system is careful for them.** That's the whole pitch.

---

*Next: `04-context-sharing.md` — Obsidian vs alternatives, with real costs.*
