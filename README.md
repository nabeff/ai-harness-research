# 📚 Our Company AI Harness — Research Pack

Everything for the AI Harness workshop, in reading order. All claims verified against Anthropic primary docs + live public repos (deep research, 108 agents, adversarial fact-checking).

| # | File | Read it for |
|---|---|---|
| 🎯 | **[00-MEETING-BRIEF.md](00-MEETING-BRIEF.md)** | **Open this in the meeting.** One-pager: problem, principle, harness, workflow, decisions, ownership. |
| 🧩 | [01-what-is-an-ai-harness.md](01-what-is-an-ai-harness.md) | The "AI Layer" explained — all 6 components (CLAUDE.md, skills, MCP, hooks, subagents, plugins) and why each exists. |
| 📦 | [02-real-examples-and-repos.md](02-real-examples-and-repos.md) | Real repos to copy from — catalogs, PM pipeline skills, the Ralph loop, guardrail infra. |
| 🛡️ | [03-guardrails-anti-bug.md](03-guardrails-anti-bug.md) | The 6-layer defense that stops non-devs breaking prod. **The core of the project.** |
| 🗂️ | [04-context-sharing.md](04-context-sharing.md) | Obsidian pricing (verified) vs alternatives — and why the harness belongs in git. |
| 🏗️ | [05-proposed-pipeline.md](05-proposed-pipeline.md) | The concrete plan for the frontend app / the backend repo / the shared schema lib: what devs build, what PMs do, rollout, ownership. |
| 📎 | [06-sources-and-caveats.md](06-sources-and-caveats.md) | Every source, confidence levels, what's unverified, one refuted claim. |

---

## The 30-second version

- **Goal:** let the CEO/PMs vibecode **without breaking prod**.
- **How:** devs build a **harness** (safety layer) around the agent; PMs use it.
- **The one principle:** *a prompt rule is a request; a hook is a guarantee.* Anything dangerous → hook or CI gate, never a prompt.
- **The PM flow:** `/grill-me → /write-a-prd → /to-tickets → build → review → PR`. PM never touches main.
- **Cost:** ~free. Harness lives in git. Obsidian only if we want a human wiki (~$4–5/user/mo for team sync).
- **Start small:** the ratchet — every mistake becomes a rule. Pilot on the frontend app with one PM.
