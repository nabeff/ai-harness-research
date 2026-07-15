# 🧩 What Is an "AI Harness"? — The Components Explained

> a teammate's planning board calls this the **"AI Layer"**: the conventions, processes, and tools you wrap **around** the agent. The model (Claude, GPT…) is the engine. **You build the harness.** This file explains each piece, what it does, and *why it exists*, all grounded in Anthropic's own documentation.

---

## The mental model

```
              ┌─────────────────────────────────────────────┐
              │                THE HARNESS                   │
              │   (the AI Layer — YOU build this)            │
              │                                              │
              │   CLAUDE.md · Skills · MCP · Hooks ·         │
              │   Subagents · Worktrees · Plugins            │
              │                                              │
              │        ┌───────────────────────┐            │
              │        │      THE AGENT         │            │
              │        │  (Claude Code, Cursor) │            │
              │        │   ┌───────────────┐    │            │
              │        │   │   THE MODEL   │    │            │
              │        │   │ Claude/GPT/…  │    │            │
              │        │   └───────────────┘    │            │
              │        └───────────────────────┘            │
              └─────────────────────────────────────────────┘
```

**Key insight:** the model is a commodity you don't control. The *harness* is where all your leverage is — it's the difference between "PM breaks prod" and "PM ships a clean PR."

> Source: [Anthropic — Extend Claude Code / Features Overview](https://code.claude.com/docs/en/features-overview): *"Extensions plug into different parts of the agentic loop."*

---

## The 6 components (verified against Anthropic docs)

### 1. `CLAUDE.md` — persistent memory / rules

**What:** A markdown file the agent reads **every session automatically**. Holds build commands, directory layout, coding conventions, "how we do things here."

**Why it matters for us:**
- The agent discovers `CLAUDE.md` by **walking up the directory tree** — so a monorepo can have a scoped file per package. the frontend app gets its own, the backend repo gets its own, the shared schema lib gets its own.
- Root-level files **survive compaction** (re-read from disk after `/compact`), so the core rules never get "forgotten" mid-session.
- **Keep each under ~200 lines** and assign an owner.

**This is where "the ratchet" lives:** every time the agent gets a convention wrong twice, you add one line here and it never makes that mistake again.

> Sources: [Anthropic Memory docs](https://code.claude.com/docs/en/memory) · [Advanced Patterns deck](https://resources.anthropic.com/hubfs/Claude%20Code%20Advanced%20Patterns_%20Subagents,%20MCP,%20and%20Scaling%20to%20Real%20Codebases.pdf)

---

### 2. Skills — reusable playbooks

**What:** A folder with a `SKILL.md` (YAML frontmatter: `name` + `description`). A step-by-step procedure the agent runs on demand — deploy flows, review checklists, "write a PRD."

**Why it matters for us:**
- **This is the PM's main interface.** A PM types `/write-a-prd` and gets a guided, repeatable flow — no coding knowledge needed.
- **Progressive disclosure:** only the name + description load at startup (cheap); the full body loads only when invoked. So you can have 50 skills without bloating context.
- **Procedural stuff belongs in a Skill, not `CLAUDE.md`.** Rule of thumb: *facts/conventions → CLAUDE.md; step-by-step procedures → Skill.*
- Distributable to the whole team as a plugin: `/plugin marketplace add <repo>` then `/plugin install`.

> Sources: [anthropics/skills](https://github.com/anthropics/skills) · [Steering Claude Code blog](https://claude.com/blog/steering-claude-code-skills-hooks-rules-subagents-and-more) · [Agent Skills overview](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview)

---

### 3. MCP servers — connections to the outside world

**What:** Model Context Protocol — an open standard that gives the agent **direct, live access** to external systems: Jira, Figma, the database, browsers (Playwright), internal APIs. Added with `claude mcp add <name>`.

**Why it matters for us:**
- A PM can say *"Add the feature described in JIRA issue ENG-4521"* and the agent **pulls the ticket itself** — no copy-paste.
- *"Update the component to match the new Figma design"* → the agent reads the Figma frame directly. This is the **Figma-to-code fidelity** path (see `05`).
- Connect a DB (read-only!) so the agent can understand the schema.
- **Rule of thumb:** connect an MCP server whenever you catch yourself copy-pasting data into the chat.

> Sources: [Anthropic MCP docs](https://code.claude.com/docs/en/mcp) · [Advanced Patterns deck](https://resources.anthropic.com/hubfs/Claude%20Code%20Advanced%20Patterns_%20Subagents,%20MCP,%20and%20Scaling%20to%20Real%20Codebases.pdf)

---

### 4. Hooks + permissions — **the ONLY real guardrail** ⚠️

**What:** Scripts that fire **automatically** on lifecycle events (before a tool runs, after an edit, on session start…). ~30 events total: `UserPromptSubmit`, `PreToolUse`, `PostToolUse`, `Stop`, `PreCompact`, etc.

**Why this is the single most important piece for us:**

> **A `CLAUDE.md` instruction is a request the model may ignore. A `PreToolUse` hook that blocks the action is enforcement.** — Anthropic

- A `PreToolUse` hook returns **allow / deny / ask** (or exit code 2) **before** a tool runs. Anthropic ships an example that blocks `rm -rf`.
- A hook `deny` **cannot be bypassed** — it blocks even under `--dangerously-skip-permissions`.
- Use hooks to: auto-run tests after every edit, block edits to `.env`, block pushes to `main`, auto-format, scan for secrets, post to Slack on completion.

**This is why non-devs can't break prod: the guardrails are mechanical, not "please be careful."**

> Sources: [Anthropic Hooks docs](https://code.claude.com/docs/en/hooks) · [Steering blog](https://claude.com/blog/steering-claude-code-skills-hooks-rules-subagents-and-more) · [claude-code-hooks-mastery](https://github.com/disler/claude-code-hooks-mastery)

---

### 5. Subagents, worktrees & agent teams — orchestration + isolation

**What:** Three tiers of parallelism/isolation (per Anthropic's Advanced Patterns deck):

1. **Parallel Claude** — multiple agents, each in its own **git worktree** (`claude --worktree`), so they can't clobber each other's files.
2. **Subagents** — delegated focused subtasks that run in **isolated context** with **limited tool access**, returning just a summary. A *code-reviewer* subagent is the classic example.
3. **Agent Teams** — a big task split across coordinating agents. ⚠️ **Experimental / disabled by default** — don't rely on this yet.

**Why it matters for us:**
- **Fresh-context review** (Matt Pocock's principle): the agent that *wrote* the code is "in the dumb zone" and misses its own bugs. A **separate reviewer subagent with fresh eyes catches them.** This is a huge anti-bug lever.
- **Worktrees = sandboxing:** the PM's agent works in an isolated copy of the repo; nothing touches the real branch until a PR.

> Sources: [Advanced Patterns deck](https://resources.anthropic.com/hubfs/Claude%20Code%20Advanced%20Patterns_%20Subagents,%20MCP,%20and%20Scaling%20to%20Real%20Codebases.pdf) · [Anthropic Agents docs](https://code.claude.com/docs/en/agents)

---

### 6. Plugins & marketplaces — packaging + distribution

**What:** Bundle CLAUDE.md conventions, skills, hooks, and MCP configs into a **plugin**, publish it to a **marketplace** (a git repo), and the whole team installs it with one command.

**Why it matters for us:** this is **how devs hand the harness to PMs.** Devs maintain one plugin repo; PMs run `/plugin install company-harness` and get all the guardrails, skills, and rules instantly. Update the repo → everyone gets the update.

> Source: [Anthropic — Discover plugins](https://code.claude.com/docs/en/discover-plugins)

---

## Summary table — what goes where

| If it's a… | Put it in a… | Because |
|---|---|---|
| Fact / convention ("we use pnpm") | `CLAUDE.md` | Loaded every session |
| Repeatable procedure ("how to write a PRD") | **Skill** | Invoked on demand, progressive disclosure |
| Connection to Jira / Figma / DB | **MCP server** | Live external access |
| Rule that must **never** be broken | **Hook** | Deterministic — can't be ignored |
| Focused sub-task / fresh-eyes review | **Subagent** | Isolated context |
| Parallel work that can't conflict | **Worktree** | File isolation |
| Something to give the whole team | **Plugin/marketplace** | One-command distribution |

---

*Next: `02-real-examples-and-repos.md` for concrete repos to copy from.*
