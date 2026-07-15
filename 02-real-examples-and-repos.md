# 📦 Real Examples & Repos to Copy From

> We do **not** build the harness from scratch. Everything below is a real, public, verified repo. Copy the patterns, delete what we don't need. Every link was fetched and confirmed live during research.

---

## ⭐ The catalogs (start here)

### [hesreallyhim/awesome-claude-code](https://github.com/hesreallyhim/awesome-claude-code)
**~50,100 ⭐ · 4,400 forks · actively maintained**

The master directory of Claude Code harness resources. Organized into categories that map straight onto our harness taxonomy:
- Multi-Agent Orchestration
- Memory & Context Persistence
- Usage & Cost Monitoring
- Observability
- Security
- Skills
- CLAUDE.md Files

**Use it as:** the index. When we need a hook / skill / MCP config, look here first.

---

### [rohitg00/awesome-claude-code-toolkit](https://github.com/rohitg00/awesome-claude-code-toolkit)
**A copy-paste starter kit** (file counts verified via GitHub API, 2026-07-15):
- **~135 subagents** across 10 categories
- **~35 curated skills**
- **42 slash commands**
- **20 hook scripts** ← copy our guardrails from here
- **15 rules**
- **7 CLAUDE.md templates** ← copy our starting `CLAUDE.md` from here
- **~14–16 MCP configs** (Jira, Figma, DB, etc.)

**Use it as:** our starting kit. Fork it, strip it down to what Our Company needs.

---

## 🧑‍💻 The PM pipeline skills (the most directly useful for us)

### [mattpocock/skills](https://github.com/mattpocock/skills)
> *"Skills for Real Engineers. Straight from my `.claude` directory."*

This is the **exact PM-facing pipeline** from a teammate's research. These are the skills a PM invokes:

| Skill | What it does |
|---|---|
| `/grill-me` | Interviews the PM about the feature, pushing back on every ambiguity until scope is crystal clear |
| `/write-a-prd` | Turns the aligned idea into a structured PRD (a "destination document") |
| `/to-tickets` | Breaks the PRD into **vertical-slice** tickets, each declaring its blocking dependencies |
| `/red-green-refactor` | Forces test-first: write failing test → confirm red → write code → green |

**Vertical slice = each ticket crosses ALL layers** (schema → service → API → frontend), thin but complete. This is the opposite of "do all the DB work, then all the API work" — and it's why the PM gets working, testable output at every step.

**Use it as:** the literal template for our PM skills. Adapt the prompts to Our Company's stack.

> Source: [Matt Pocock — Workflow for AI Coding (AI Engineer 2026)](https://leomax.fyi/blog/matt-pocock-workflow-for-ai-coding/)

---

## 🔁 The autonomous loop (ticket → PR, hands-off)

### [snarktank/ralph](https://github.com/snarktank/ralph) · [ralphloop.sh](https://ralphloop.sh)

An agent loop that runs a coding tool **repeatedly until every PRD item is done.** Each iteration spawns a **fresh instance with clean context** (memory persists only via git history + `progress.txt` + `prd.json`).

**Per-iteration pipeline:**
```
1. Pick highest-priority story where passes:false
2. Implement THAT ONE story
3. Run quality checks (typecheck + tests)
4. Commit ONLY if checks pass
5. Mark story passes:true
6. Append learnings to progress.txt
7. Repeat until all pass (or hit max-iterations)
```

**The critical safety insight:** Ralph's guardrail *is* the green CI. Broken code compounds across iterations, so **tests + typecheck are the ratchet** that keeps it safe. It only works if tickets are **right-sized** (one context window each) — which is exactly why `/to-tickets` matters.

- ✅ Right-sized: "add a DB column + migration", "add a UI component"
- ❌ Too big: "build the dashboard", "add authentication" → must be decomposed

**Use it as:** the pattern for hands-off overnight/AFK feature builds, once tickets are well-scoped.

---

## 🛡️ Guardrail infrastructure (real, copyable)

### [rulebricks/claude-code-guardrails](https://github.com/rulebricks/claude-code-guardrails)
Intercepts **every** tool call via a `PreToolUse` hook and routes it to a policy API that returns **allow / deny / ask**:
```
Claude Code → PreToolUse hook → Policy API → allow / deny / ask
```
Supports **conditional logic**, e.g. *"allow `rm -rf` on `node_modules`, deny it everywhere else."*

**Use it as:** the model for a **centralized, dev-owned policy** governing what all PM agents may do. (Or start simpler with plain hook scripts — see `03`.)

---

### [disler/claude-code-hooks-mastery](https://github.com/disler/claude-code-hooks-mastery)
Reference implementation of the full hook lifecycle with copyable examples (exit-code-2 blocking, the `rm` blocker, etc.).

**Use it as:** the how-to for writing our own hook scripts.

---

## 🏭 Full SDLC orchestration plugins (advanced — evaluate later)

> ⚠️ These are powerful but sourced from secondary lists and have **drifted in version** since research. Treat counts as illustrative; evaluate before adopting. Good for *inspiration* on how a full pipeline is structured.

### [avelikiy/great_cto](https://github.com/avelikiy/great_cto)
*"The orchestration layer above the coding agent you already use."* A full SDLC pipeline: `spec → scaffold → backend → frontend → integrate → test → deploy` with named agents (tech-lead, senior-dev, qa-engineer, security-officer, devops…), a multi-angle code review, and a **two-gate human-approval flow**.

### [rohitg00/pro-workflow](https://github.com/rohitg00/pro-workflow)
Bundles guardrail infra: **parallel git worktrees** + many hook types (quality gates, commit validation, secret scanning) in a `Research → Plan → Implement → Review` flow.

---

## What we actually copy (recommended shortlist)

| Need | Copy from |
|---|---|
| Starting `CLAUDE.md` templates | awesome-claude-code-toolkit `/templates` |
| PM pipeline skills | **mattpocock/skills** (`grill-me`, `write-a-prd`, `to-tickets`) |
| Guardrail hooks | awesome-claude-code-toolkit `/hooks` + claude-code-hooks-mastery |
| Centralized policy (later) | rulebricks/claude-code-guardrails |
| Hands-off feature loop (later) | snarktank/ralph |
| Full-pipeline inspiration | great_cto, pro-workflow |

---

*Next: `03-guardrails-anti-bug.md` — the specific mechanisms that stop non-devs breaking prod.*
