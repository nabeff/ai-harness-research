# Self-Healing: Bugs That File Themselves

Today a bug in the app gets noticed by a user or a team member, someone remembers to write it up, it sits in a backlog, and eventually a developer picks it up. Every step in that chain is slow and lossy. The self-healing idea removes the human origination entirely: the moment something breaks in production, the system sees it, understands it, files a proper ticket, and pushes that ticket into the same pipeline that builds everything else. The loop closes on itself.

## The loop

```
 real user hits a bug
        │
        ▼
 monitoring catches the error (stack trace, context, frequency)
        │
        ▼
 an agent investigates:
   • what broke and where
   • which recent change likely caused it
   • how many users are affected
   • a first hypothesis for the fix
        │
        ▼
 a ticket is created automatically, fully written
        │
        ▼
 the ticket enters the pipeline like any other
   (build ─▶ review ─▶ merge)
        │
        ▼
 fix ships · the ticket closes · the loop is done
```

## Station by station

**Catch it.** An error monitoring layer sits in the live app and records real failures as they happen, with the full technical context: what the error was, where in the code, what the user was doing, and how often it is occurring. This part is mature, off-the-shelf technology. The app already knows when it is hurting; we just have to listen.

**Understand it.** An investigation agent takes the raw error and does what a good developer does first: it reads the stack trace, looks at what changed recently, correlates the error with the most likely causative change, estimates the blast radius (one user or ten thousand), and forms a first guess at the root cause. Instead of a cryptic error dump, the output is a human-readable explanation.

**File it.** The system opens a ticket that is actually good: a clear title, the error and how to reproduce it, the suspected cause, the affected users, a link to the pull request that probably introduced it, and a suggested direction for the fix. This is a better bug report than most humans write, and it is written in seconds, every time, without anyone remembering to do it.

**Fix it.** That ticket is not special. It flows into the exact same pipeline as feature work: an agent picks it up, writes the fix on an isolated branch, tests it, opens a pull request, and the AI reviewer judges it. A bug fix gets the same gates as everything else, so a hurried fix cannot itself break something new.

**Close the loop.** The fix ships, the monitoring confirms the error has stopped, and the ticket closes. Nobody had to notice the bug, nobody had to write it up, nobody had to remember to follow up. The system healed itself.

## Prioritizing on its own

Not every bug deserves the same urgency, and the system can tell the difference without being asked. An error hitting thousands of users on the checkout page is not the same as a cosmetic glitch one person saw once. Because the investigation step already estimates severity and reach, the pipeline can route accordingly: the serious ones jump the queue and can even pull in a human immediately, while the minor ones wait their turn in the normal flow. The team wakes up to "we caught and fixed a payment bug at 3am, here is what happened," not to an outage.

## Why this changes the math

Two things make this more than a convenience.

First, it collapses the time between a bug appearing and a fix being in flight from days to minutes. The most expensive part of a bug is usually how long it lives, not how hard it is to fix. Catching and starting the fix immediately shrinks that cost dramatically.

First-mile honesty: the system starts the fix immediately, but a serious fix still passes through review and, when the rules say so, a human, before it ships. Fast to start, careful to finish.

Second, it turns the whole app into a feedback source that improves the harness. Every real bug is a lesson about a gap in the rules or the tests. Fold that lesson back in, add the rule, add the test, and that entire class of bug is walled off for good. The app teaches the pipeline how to stop breaking, and it gets quieter over time on its own.

## What to build, concretely

- Error monitoring in the live app that captures failures with full context.
- An investigation agent that turns a raw error into a written diagnosis with a suspected cause and blast radius.
- An automatic ticket creation step that files a complete, well-structured bug ticket into the board.
- A routing rule that escalates high-severity, high-reach bugs to a human immediately and lets minor ones flow through the normal pipeline.
- A confirmation step that closes the ticket only once monitoring shows the error has actually stopped.

The pieces exist today. The work is connecting them into a loop that runs without anyone holding it up.

*Sources for the mechanics behind this file are listed in 06-sources.md (error-monitoring-to-ticket integrations and autonomous bug-reporting agents).*
