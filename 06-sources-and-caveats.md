# 📎 Sources, Confidence & Caveats

> Full transparency on what's verified vs. what to double-check. Research method: 5 search angles → 26 sources fetched → 128 claims extracted → 25 adversarially verified (3-vote, need 2/3 to kill) → 24 confirmed, 1 refuted.

---

## Confidence summary

- **HIGH (primary Anthropic docs + verified repos):** the harness anatomy (§1), CLAUDE.md/skills/MCP/hooks behavior, the hooks-are-the-only-real-guardrail principle, the ratchet methodology, the Ralph loop, the awesome-* catalogs, Obsidian pricing. **Trust these fully.**
- **MEDIUM (secondary lists + vendor self-description):** the full-SDLC plugins (great_cto, pro-workflow) — mechanisms are documented but counts have drifted and aren't independently benchmarked. **Use for inspiration, evaluate before adopting.**

---

## Primary sources (Anthropic — highest trust)

- [Features Overview / Extend Claude Code](https://code.claude.com/docs/en/features-overview)
- [Memory (CLAUDE.md)](https://code.claude.com/docs/en/memory)
- [Hooks](https://code.claude.com/docs/en/hooks)
- [MCP](https://code.claude.com/docs/en/mcp)
- [Agents / Subagents](https://code.claude.com/docs/en/agents)
- [Discover Plugins](https://code.claude.com/docs/en/discover-plugins)
- [Agent Skills overview](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview)
- [anthropics/skills](https://github.com/anthropics/skills)
- [Steering Claude Code (blog)](https://claude.com/blog/steering-claude-code-skills-hooks-rules-subagents-and-more)
- [Advanced Patterns: Subagents, MCP, Scaling (PDF deck)](https://resources.anthropic.com/hubfs/Claude%20Code%20Advanced%20Patterns_%20Subagents,%20MCP,%20and%20Scaling%20to%20Real%20Codebases.pdf)

## Repos & practitioners

- [hesreallyhim/awesome-claude-code](https://github.com/hesreallyhim/awesome-claude-code) (50k⭐)
- [rohitg00/awesome-claude-code-toolkit](https://github.com/rohitg00/awesome-claude-code-toolkit)
- [mattpocock/skills](https://github.com/mattpocock/skills) — the PM pipeline skills
- [snarktank/ralph](https://github.com/snarktank/ralph) + [ralphloop.sh](https://ralphloop.sh)
- [rulebricks/claude-code-guardrails](https://github.com/rulebricks/claude-code-guardrails)
- [disler/claude-code-hooks-mastery](https://github.com/disler/claude-code-hooks-mastery)
- [avelikiy/great_cto](https://github.com/avelikiy/great_cto)
- [rohitg00/pro-workflow](https://github.com/rohitg00/pro-workflow)
- [Matt Pocock — Workflow for AI Coding notes](https://leomax.fyi/blog/matt-pocock-workflow-for-ai-coding/)

## Pricing sources

- [Obsidian Pricing (official)](https://obsidian.md/pricing)
- [Obsidian Pricing 2026 breakdown](https://aiproductivity.ai/blog/obsidian-pricing/)
- [Obsidian free for business (Medium)](https://medium.com/@michaelswengel/obsidian-is-now-completely-free-to-use-even-for-businesses-62db839d2695)

---

## ⚠️ Caveats — flag these in the meeting

1. **Agent Teams is experimental / disabled by default.** Anthropic's Mar-2026 deck called it "research preview"; the live docs now say "Experimental and disabled by default." **Don't build the plan on it.** Use subagents + worktrees (both stable) instead.

2. **great_cto / pro-workflow counts have drifted.** The toolkit list said great_cto had "7 agents"; its own repo now advertises ~67. pro-workflow's hook count is higher than listed. Numbers are illustrative — evaluate the current repos before adopting.

3. **Guardrail reliability isn't benchmarked.** External policy-API guardrails (rulebricks) and LLM-powered quality-gate hooks describe the mechanism but nobody's published false-positive/false-negative rates at team scale. Start with simple deterministic hooks (exit-code-2 blockers) which are 100% reliable; layer smarter ones later.

4. **Figma-to-code fidelity is unproven for our stack.** The Figma MCP path exists and is confirmed, but pixel-accuracy on the the frontend app Next.js app + what design-token/Code-Connect setup it needs wasn't tested. **Recommend a quick spike before promising design fidelity.**

5. **One refuted claim (excluded):** the "gstack" plugin does **not** model a role-based CEO/EngManager/QA harness (0-3 vote against). Ignore any reference to it.

---

## What the research did NOT fully cover (do before/at meeting)

- Whether we already have branch protection + required CI on `staging`/`main` (this is Layer 6, the final wall — confirm internally).
- The specific reliability of the Ralph loop on *our* codebases (it's proven generally; pilot it small).
- Exact Notion team pricing for our seat count (varies; check if we already pay for it).
