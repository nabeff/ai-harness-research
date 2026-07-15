# Sources

Everything in this pack is grounded in primary documentation and real, public projects. This page lists them so any claim can be checked.

## Primary documentation (Anthropic)

- [Features Overview and Extend Claude Code](https://code.claude.com/docs/en/features-overview)
- [Memory (CLAUDE.md)](https://code.claude.com/docs/en/memory)
- [Hooks](https://code.claude.com/docs/en/hooks)
- [MCP](https://code.claude.com/docs/en/mcp)
- [Agents and Subagents](https://code.claude.com/docs/en/agents)
- [Code Review](https://code.claude.com/docs/en/code-review)
- [Discover Plugins](https://code.claude.com/docs/en/discover-plugins)
- [Agent Skills overview](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview)
- [anthropics/skills](https://github.com/anthropics/skills)
- [Steering Claude Code (blog)](https://claude.com/blog/steering-claude-code-skills-hooks-rules-subagents-and-more)
- [Advanced Patterns: Subagents, MCP, Scaling (deck)](https://resources.anthropic.com/hubfs/Claude%20Code%20Advanced%20Patterns_%20Subagents,%20MCP,%20and%20Scaling%20to%20Real%20Codebases.pdf)

## The autonomous pipeline, review, and self-healing

- [Claude Code as a GitHub-native agent: the issue-to-merge loop](https://saulius.io/blog/claude-code-github-native-agent-issue-to-merge-loop)
- [anthropics/claude-code Code Review plugin](https://github.com/anthropics/claude-code/blob/main/plugins/code-review/README.md)
- [Automate code reviews on every PR with Claude Code and GitHub Actions](https://dev.to/myougatheaxo/automate-code-reviews-on-every-pr-with-claude-code-github-actions-599p)
- [Sentry and Jira integration (error to ticket)](https://sentry.io/integrations/jira/)
- [Autonomous bug reporting: AI agents write tickets](https://scrolltest.com/autonomous-bug-reporting-ai-agents-jira-reproduction-steps/)

## Repos and practitioners

- [hesreallyhim/awesome-claude-code](https://github.com/hesreallyhim/awesome-claude-code)
- [rohitg00/awesome-claude-code-toolkit](https://github.com/rohitg00/awesome-claude-code-toolkit)
- [mattpocock/skills](https://github.com/mattpocock/skills) (the PM pipeline skills)
- [snarktank/ralph](https://github.com/snarktank/ralph) and [ralphloop.sh](https://ralphloop.sh)
- [rulebricks/claude-code-guardrails](https://github.com/rulebricks/claude-code-guardrails)
- [disler/claude-code-hooks-mastery](https://github.com/disler/claude-code-hooks-mastery)
- [Matt Pocock, Workflow for AI Coding (notes)](https://leomax.fyi/blog/matt-pocock-workflow-for-ai-coding/)

## Context tooling and pricing

- [Obsidian pricing (official)](https://obsidian.md/pricing)
- [Obsidian pricing 2026 breakdown](https://aiproductivity.ai/blog/obsidian-pricing/)

## Two honest notes

**The AI reviewer does not self-approve.** By design the review agent comments through a bot identity and cannot formally approve a pull request. The system reads the reviewer's machine-readable verdict and the test result, then applies a simple merge rule. Intelligence from the AI, final action from an auditable rule. This separation is a safety feature, covered in 08.

**Start deterministic, then add judgment.** Simple enforced rules (block secrets, block destructive commands, require green tests) are completely reliable and should come first. AI-powered review and auto-merge are layered on top and turned up as they prove themselves, never trusted blindly on day one.
