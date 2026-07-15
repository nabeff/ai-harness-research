# 🎯 Our Company AI Harness — Meeting Brief

> **One-pager to open in the meeting.** Everything below is backed by verified research (Anthropic primary docs + real public repos). Full detail lives in the other files in this folder.

---

## The problem we're solving

Our CEO and PMs want to **vibecode** — build features with an AI coding agent. Today when non-devs do this, they **break code, introduce bugs, and devs have to clean up after them.**

**The fix is not "train the PMs to code better."** The fix is to build a **harness**: a devs-owned safety layer wrapped around the coding agent, so that a PM *cannot* break prod even if they try — the guardrails are mechanical, not based on the PM being careful.

---

## The one principle that makes this work

> **A rule written in a prompt is a _request_. A rule written in a _hook_ is a _guarantee_.**

Anthropic says this explicitly. Instructions in `CLAUDE.md` ("never touch `.env`", "never push to main") are advisory — the model can and will ignore them under pressure or a long session. A **hook** (a script that runs automatically before every action) can *hard-block* the action. A hook `deny` blocks the tool **even if the user runs `--dangerously-skip-permissions`** — the PM literally cannot bypass it.

**So: anything that must never happen goes in a hook or CI gate, never in a prompt.**

---

## The harness = 6 pluggable pieces (devs build these once)

| Piece | What it does | Who owns it |
|---|---|---|
| **`CLAUDE.md`** | Persistent project context the agent reads every session (conventions, build commands, architecture) | Devs |
| **Skills** | Reusable step-by-step playbooks (`/write-a-prd`, `/deploy`, `/review`) the PM invokes | Devs |
| **MCP servers** | Live connections to Jira, Figma, the DB — so "implement ticket ENG-4521" just works | Devs |
| **Hooks + permissions** | The **only** deterministic guardrail. Auto-run tests, block dangerous commands, format on save | Devs |
| **Subagents / worktrees** | Isolate & parallelize work; a reviewer agent with fresh eyes catches the implementer's bugs | Devs |
| **Plugins / marketplace** | Package all of the above and distribute to the team with one command | Devs |

---

## The PM workflow (what a PM actually does)

This is a real, proven pipeline (Matt Pocock's `.claude` setup + the Ralph loop). PM never edits code directly:

```
1. /grill-me      → agent interviews the PM until the feature scope is crystal clear
2. /write-a-prd   → agent writes the spec (PRD)
3. /to-tickets    → agent splits the PRD into bite-sized "vertical slice" tickets
4. implement      → agent builds ONE ticket at a time, with a fresh context each time
5. test + review  → tests + a separate reviewer agent gate every ticket (green CI = safe)
6. PR             → dev reviews & merges. PM never touches main.
```

**The safety net is green CI, not the human.** If tests fail, the code doesn't ship — automatically.

---

## Context sharing — the cheap, correct answer

**Don't buy Obsidian/Notion for the harness itself.** The harness files (`CLAUDE.md`, skills, hooks) **live in the git repo**. The agent reads them from disk automatically; they're versioned, PR-reviewed, and shared for free.

- **Obsidian**: app is **free**, and **free for commercial use as of Feb 2026**. Sync is **$4–5/user/mo**, Publish $8–10/site/mo. Fine as a *human* knowledge wiki, **not** where harness files should live.
- **Recommendation**: harness files → **git repo**. Human research/notes → Obsidian (free tier) or Notion, your call. See `04-context-sharing.md`.

---

## What we copy instead of building from scratch

- **[awesome-claude-code](https://github.com/hesreallyhim/awesome-claude-code)** — 50k⭐ catalog of harness resources
- **[awesome-claude-code-toolkit](https://github.com/rohitg00/awesome-claude-code-toolkit)** — 135 agents, 20 hooks, 15 rules, MCP configs — copyable starter kit
- **[mattpocock/skills](https://github.com/mattpocock/skills)** — the exact PM pipeline skills (`grill-me`, `write-a-prd`, `to-tickets`)
- **[snarktank/ralph](https://github.com/snarktank/ralph)** — the autonomous ticket-to-PR loop
- **[rulebricks/claude-code-guardrails](https://github.com/rulebricks/claude-code-guardrails)** — centralized allow/deny/ask policy layer

---

## Proposed decision for today

1. **Adopt the "harness = devs own it, PMs use it" model.** ✅ / ❌
2. **Start small (the ratchet):** don't build everything up front. Every repeated mistake → a rule. Every repeated playbook → a skill. Every must-never-happen → a hook.
3. **Pilot on ONE repo** (recommend the frontend app — most PM-visible, UI work) with ONE PM before rolling out.
4. **Assign ownership** — see the split in `05-proposed-pipeline.md` and fill the Owner column in your board.

---

## Ownership — suggested split (fill in the planning board)

| Area | Suggested owner |
|---|---|
| `CLAUDE.md` files per repo (the frontend app / the backend repo / the shared schema lib) | The dev who owns that repo |
| Guardrail hooks (block prod, block `.env`, test gates) | 1 senior dev (security-minded) |
| PM pipeline skills (`grill-me` → `to-tickets`) | 1 dev + 1 PM pairing |
| MCP setup (Jira, Figma, DB) | Whoever owns infra |
| Onboarding the first PM + writing the "PM playbook" | 1 dev champion |

---

*Full research, citations, and copy-paste config in the other files in this folder. Start with `01` if you want the "what is a harness" explainer, `05` for the concrete Our Company plan.*
