# 🗂️ Context Sharing — Obsidian vs. Alternatives

> You asked specifically about Obsidian and whether it's free. Here's the verified answer — plus the more important point: **for the harness itself, the right home is the git repo, not a separate notes app.**

---

## The key distinction (this resolves the whole question)

There are **two different kinds of `.md` files**, and they belong in different places:

| Kind | Example | Where it lives | Why |
|---|---|---|---|
| **Harness files** (agent-readable) | `CLAUDE.md`, skills, hooks, MCP configs | **The git repo** | The agent reads them from disk automatically; they're versioned, PR-reviewed, and shared for free |
| **Human knowledge** (not agent-readable) | Research notes, meeting minutes, brainstorms, this very folder | Obsidian / Notion / wiki | Human-facing, doesn't need to be in the codebase |

**Don't put harness files in Obsidian.** Claude Code reads `CLAUDE.md` and skills **from the repo on disk**, hierarchically, and they survive compaction. Putting them in a separate notes app breaks that — the agent can't see them. For the harness, **markdown-in-git is the default winner**: versioned, reviewed via PR, no extra tool, no cost.

> This follows directly from the verified Anthropic docs on `CLAUDE.md` discovery and skills loading (see `01`).

---

## Obsidian pricing — the verified facts (2026)

| Item | Cost | Notes |
|---|---|---|
| **Core app** | **Free** | No sign-up, no feature limits. Linking, graph, canvas, 4,300+ plugins all free. |
| **Commercial use** | **Free (as of Feb 2026)** | The old "$50/user/yr if company revenue > $1M" requirement was **removed**. Companies can now use it free. |
| **Sync** (multi-device, shared vaults, E2E encryption, version history) | **$4/user/mo** annual · $5/user/mo monthly | This is what a *team* needs to share an Obsidian vault. |
| **Publish** (turn notes into a website) | **$8/site/mo** annual · $10/site/mo monthly | Only if you want a public/internal published site. |
| **Catalyst** | $25 one-time | Optional, beta builds + badges. |

**Bottom line on Obsidian:** the app is free, even commercially. But **team collaboration on a shared vault requires Obsidian Sync (~$4–5/user/mo)** — otherwise everyone has their own local vault with no sharing.

> Sources: [Obsidian Pricing (official)](https://obsidian.md/pricing) · [Obsidian Pricing 2026 breakdown](https://aiproductivity.ai/blog/obsidian-pricing/) · [Obsidian now free for business (Medium)](https://medium.com/@michaelswengel/obsidian-is-now-completely-free-to-use-even-for-businesses-62db839d2695)

---

## The alternatives compared

| Option | Cost | Agent can read it? | Team sync | Best for |
|---|---|---|---|---|
| **Markdown in the git repo** ⭐ | **Free** | ✅ Yes (native) | ✅ via git/PRs | **The harness itself** — CLAUDE.md, skills, hooks |
| **Obsidian** (free app) | Free app; **Sync $4–5/user/mo** for shared vault | ❌ No (external) | Only with paid Sync | Human notes, personal knowledge graph |
| **Notion** | Free tier limited; team plans ~$10+/user/mo | ❌ No (external; MCP exists but heavier) | ✅ Built-in | Rich human docs, cross-functional wiki, non-tech friendly |
| **GitHub/GitLab wiki** | Free (with repo) | Partially | ✅ via git | Lightweight human docs next to code |
| **Google Docs / existing tools** | Already paid | ❌ No | ✅ | Whatever you already use for meetings |

---

## Recommendation for Our Company

**Two-tier setup:**

1. **Harness layer → git repo. Always. Free.**
   `CLAUDE.md` files, skills, hooks, and MCP configs live *in* the frontend app / the backend repo / the shared schema lib (or a dedicated `company-harness` plugin repo). Versioned, PR-reviewed, agent-readable, zero cost. **This is non-negotiable — it's how the agent actually reads them.**

2. **Human knowledge layer → whatever's lowest-friction.**
   - If the team already lives in **Notion** → keep research/notes there. No new tool.
   - If people love the local markdown + graph experience → **Obsidian free tier** individually is fine; only pay for **Sync ($4–5/user/mo)** if you genuinely need a shared team vault.
   - Honestly, for *harness documentation*, a `/docs` folder of markdown in the harness repo is often enough and keeps everything in one place.

**Don't spend money to solve a problem git already solves for free.** Obsidian/Notion are for *humans reading humans*, not for feeding the agent.

---

## A note on this research folder

The files you're reading now are the **human knowledge** kind. Drop this whole `ai-harness-research/` folder into Obsidian or Notion as shared meeting reference — that's a perfectly good use of those tools. Just don't confuse it with where the live harness config lives (that's the repo).

---

*Next: `05-proposed-pipeline.md` — the concrete plan for our stack.*
