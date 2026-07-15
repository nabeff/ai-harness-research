# AI Review and Auto-Merge

This is the heart of the "dependable to us" idea. A PM finishes a piece of work and opens a pull request. Instead of waiting for a developer to find time, an AI reviewer reads it, checks it against what was actually asked for, and either lets it through or sends it back with reasons. The goal is a system you can trust to move safe work forward on its own and to stop unsafe work by itself.

## What actually happens when a PR opens

```
 PR opens
    │
    ▼
 ┌──────────────────────────────────────────┐
 │  Automated checks run in parallel         │
 │   • tests + type check + lint (CI)        │
 │   • AI reviewer reads the diff vs the spec │
 │   • security review scans for risks        │
 └──────────────────────────────────────────┘
    │
    ▼
 Each reviewer posts findings tagged by severity
 (blocking · important · minor · nitpick)
    │
    ▼
 ┌──────────── the decision ────────────┐
 │  MERGE if:                            │
 │    • tests green                       │
 │    • zero blocking / important findings│
 │    • requirements satisfied            │
 │  REJECT otherwise, with written reasons│
 └───────────────────────────────────────┘
    │
    ├── clean  ─▶ merges automatically, ticket closes
    └── issues ─▶ sent back to the build agent to fix, then re-reviewed
```

## The honest mechanics (so we build it right)

There is one real constraint worth naming up front, because it shapes the whole design. The AI reviewer comments through a bot identity, and a bot cannot formally "approve" a pull request the way a person can. That sounds like a limitation. It is actually the thing that makes this safe.

So the design does not ask the AI to flip the final switch. Instead the AI produces a clear, machine-readable verdict (how many blocking issues, how many important, requirements met yes or no), and the pipeline itself reads that verdict and decides whether to merge. The intelligence comes from the AI. The final action comes from a simple, auditable rule in the automation. That separation is exactly what you want: a smart judge and a dumb, predictable executioner. No single component can both decide and act, which means nothing goes to production on a whim.

In plain terms:

> The AI decides whether the work is good. The pipeline decides whether to merge, by reading a rule anyone can inspect. When both line up, the merge happens with no human in the middle. When they do not, it stops.

## What the reviewer checks

The reviewer is not just looking for typos. It is given the original requirements and the team's rules, and it judges the change across several angles at once:

- Does it actually do what the ticket asked for, all of it, nothing missing
- Does it break anything that used to work
- Are there security risks (leaked secrets, unsafe input, exposed data)
- Does it follow the team's conventions and design system
- Are there tests, and do they cover the real behavior
- Is it readable and maintainable, or a mess someone will regret

Each finding gets a severity. Blocking and important findings stop the merge. Minor notes and nitpicks are recorded but do not hold anything up. That severity split is what lets the system be strict where it counts and relaxed where it does not, instead of blocking on every stylistic quibble.

## The fresh-eyes rule

A subtle but critical point: the reviewer must be a different agent from the one that wrote the code, starting clean. An agent that just spent a long session writing a feature is, in a real sense, too close to it. It has convinced itself the code is right and it will wave its own mistakes through. A fresh reviewer that sees only the diff and the requirements, with none of the author's reasoning, catches what the author cannot. This is not a nice-to-have. It is the difference between a review that works and a rubber stamp.

## Why this is safe even when it is wrong

The reviewer will sometimes be wrong. That is fine, because it is never the last line of defense, it is one of several:

- The tests still have to pass. An AI opinion cannot override red tests.
- The security scan runs independently.
- Branch protection means the change lands on a safe branch and goes through the same gate as everything else.
- Anything genuinely high-stakes can be routed to a human automatically (see below).

The worst realistic outcome is a pull request that does not merge, or occasionally one that gets sent back when it did not need to be. Neither of those breaks production. The system fails toward "nothing ships" rather than "something bad ships," which is the correct direction to fail.

## Turning the dial: from assisted to autonomous

You do not flip this on at full strength on day one. You turn a dial as trust grows, and this is where being deliberate pays off:

**Level 1, assisted.** The AI reviews and comments. A developer still clicks merge. The team watches how good the reviews are.

**Level 2, gated auto-merge on low-risk work.** For small, well-understood changes (copy edits, a new component, a config tweak), if tests are green and the AI review is clean, the pipeline merges on its own. Anything risky still waits for a human. This is the sweet spot to start earning trust.

**Level 3, autonomous by default.** Most work merges on its own. Humans are pulled in only by exception, when a change touches something sensitive (payments, auth, data migrations, infrastructure), or when the reviewer itself flags "this needs a person."

The dial is set by rules the team writes and can change any day. A change to a payment file always needs a human. A change to a marketing page can fly through. The system knows the difference because the team told it once, in a rule, and never has to repeat it.

## What to build, concretely

The pieces here are real and available today:

- A CI job that runs an AI reviewer on every pull request in headless mode, posting structured, severity-tagged findings.
- A separate security review job running in parallel.
- A small merge rule in the pipeline that reads the severity counts plus the test result and decides: merge, or send back with the written reasons attached.
- A rejection path that hands the findings back to the build agent so it fixes and re-submits, then the whole gate runs again.
- A routing rule that sends sensitive changes to a human regardless of the AI verdict.

None of this requires inventing new technology. It requires wiring existing pieces into a loop and setting the dial where the team is comfortable, then turning it up as the reviews prove themselves.

*Sources for the mechanics behind this file are listed in 06-sources.md (Claude Code Code Review docs, the GitHub-native issue-to-merge loop, security review action).*
