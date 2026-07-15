# The Vision

Imagine a PM has an idea in the morning. They describe it out loud. By the afternoon it is live in the product, tested, reviewed, and shipped, and they never opened a code editor. When something breaks in the app, it fixes itself before most people notice. That is where this is going. This page is the short version. The rest of the folder is how it works.

## What we are building

A pipeline that turns ideas into shipped, working software with AI doing the labor and people supplying the judgment. Anyone on the team, technical or not, can build real features by describing what they want. The system handles the writing, testing, reviewing, and shipping, and it refuses to let anything broken reach production.

This is not "let AI write code and hope." It is a controlled assembly line with a gate at every step. Work only moves forward when it passes the gate, so a vague idea, a bad design, or buggy code physically cannot make it to the end. The line runs on its own, and it supervises itself.

## The three big ideas

**Anyone can build.** A PM speaks an idea, the system interviews them until it is clear, writes the spec, designs the screens, breaks it into small tasks, and builds them. The PM's job is to describe and to judge, never to write code.

**It reviews and ships itself.** When a piece of work is done, an AI reviewer reads it against the original request and the team's rules. If it is clean and the tests pass, it merges on its own. If something is wrong, it is sent back with clear reasons and fixed automatically. The system is dependable enough to move safe work forward without waiting on anyone.

**It heals itself.** When a bug hits the live app, the system catches it, understands it, writes a proper ticket, and pushes that ticket into the same pipeline that builds everything else. Bugs become fixes without anyone having to notice and file them.

## Why it is safe

The safety is mechanical, not a matter of being careful. A few ideas do all the work:

> A rule written as a suggestion is a request the AI can ignore. A rule enforced by the system is a guarantee it cannot.

Anything that must never happen (touching secrets, deleting data, shipping to production without passing the gate) is enforced by the machinery, not by asking nicely. The person using the system cannot bypass it, because the guardrails do not depend on them. The worst thing that can happen is that a piece of work does not ship. Nothing reaches users without passing tests, passing review, and clearing the rules the team set once.

## How the work flows

```
 IDEA ─▶ GRILL ─▶ SPEC ─▶ DESIGN ─▶ TICKETS ─▶ BUILD ─▶ REVIEW ─▶ MERGE ─▶ WATCH
  speak  agent    written  real     small,     AI      AI judges  auto on   bugs file
  it     asks     for you  design   ordered    writes  vs the     green,    themselves
         until             system   pieces     + tests  spec       reasons   and loop
         clear                                                     on reject  back
```

Humans supply judgment (what to build, which design, is this good enough). The machine supplies labor (writing, testing, reviewing, shipping, watching). The gates make it trustworthy.

## Reading order

- **01 What is a harness** the foundation, the pieces the whole thing is built from
- **07 The autonomous pipeline** the full line from idea to shipped, station by station
- **08 AI review and auto-merge** how the system reviews work and ships it on its own, dependably
- **09 Self-healing bugs** how bugs file and fix themselves
- **03 Guardrails** why non-technical people cannot break anything
- **02 Real examples** the real tools and repos this is built from
- **04 Context sharing** where the team's shared knowledge lives
- **05 The rollout** how we bring it in, step by step, and who owns what

## The long game

This is not a tool the team operates forever by hand. It is a system that gets better on its own. Every mistake it makes becomes a rule so it never repeats it. Every real bug becomes a lesson that walls off a whole class of future bugs. It gets more capable and more dependable every week, which frees the team to spend their attention on the only thing that still needs a human: deciding what is worth building.
