# The Autonomous Pipeline

The harness is the foundation. This is where it goes: a pipeline that carries an idea from a sentence in someone's head all the way to live, working code, with the AI doing the heavy lifting at every stage and humans stepping in only where judgment actually matters. Think of it as an assembly line where each station is an AI agent with one job, and the line only moves forward when the work passes the gate.

## The full line, end to end

```
 IDEA ─▶ GRILL ─▶ PRD ─▶ DESIGN ─▶ TICKETS ─▶ BUILD ─▶ REVIEW ─▶ MERGE ─▶ WATCH
   │       │       │        │          │         │         │         │        │
 a PM   agent   spec is  Figma +   vertical  agent    AI judges  auto on   bug found
 speaks  asks   written  proto     slices,   writes   the PR     green,    creates a
 an idea until           variants  ordered   the code against    reasons   ticket and
        scope is                   by deps            the spec   on reject  loops back
        clear
```

Each station below says what the agent does, what the gate checks, and where a human is in the loop.

## Station 1 · Grill

The PM speaks a rough idea. A "grilling" agent interviews them like a sharp product lead would: what problem, for whom, what does success look like, what happens at the edges, what is explicitly out of scope. It refuses to move on while anything is vague. The output is a set of answers concrete enough to write down.

Why it matters: most bad AI code traces back to a vague request. Grilling front-loads the thinking so the machine is never guessing.

Human in the loop: the PM, answering questions. That is the only human work in this whole station.

## Station 2 · PRD

A second agent turns those answers into a structured product spec (a PRD). This is not a document anyone reads cover to cover. It is fuel for the next stations, a precise description the downstream agents consume. It captures the user problem, the solution, target metrics, and constraints.

Gate: the PM skims it and confirms "yes, that is what I meant." One glance, plain English.

## Station 3 · Design

For anything with a UI, a design agent generates several visual variations as clickable prototypes, pulling from the existing design system so it looks like the real product and not generic AI output. The team picks the one that feels right, or asks for another round. The chosen design becomes a reference the coding agents can see directly.

Why it matters: without a visual reference, coding agents invent their own look. Feeding them the real design system is what makes the output actually match the brand.

Human in the loop: pick the winning variation. Taste is a human call.

## Station 4 · Tickets

A "to-tickets" agent breaks the spec into small, buildable pieces. The key discipline: each ticket is a vertical slice, a thin piece that goes all the way through the stack (data, logic, interface) rather than a horizontal layer. Each ticket declares which other tickets block it, so the work has a natural order. These land on the Kanban board automatically.

Why it matters: small, ordered, self-contained tickets are what let the AI finish each one cleanly in a single focused session. Oversized tickets are the number one cause of sloppy AI code.

## Station 5 · Build

An implementation agent picks up one ticket at a time with a fresh, uncluttered context. It reads the ticket, explores the relevant code, plans, writes the change, and runs the tests and type checks itself, iterating until they pass. It works on an isolated branch, never on the live code. When green, it opens a pull request linked back to the ticket.

The important shift here: this is a loop, not a one-shot prompt. The agent is given checks it can run on its own, and it keeps going until the checks are satisfied. That self-verification is what turns "a plausible guess" into "code that actually compiles and passes tests."

## Station 6 · Review (the AI gatekeeper)

This is the part you asked to push hardest on, so it gets its own file: **08-ai-review-and-auto-merge.md**. In short: when the PR opens, one or more reviewer agents read the diff with fresh eyes and judge it against the original requirements and the team's rules. They post findings tagged by severity. Nothing here relies on the agent that wrote the code to catch its own mistakes, the reviewer is deliberately separate.

## Station 7 · Merge (dependable, automatic)

If the review comes back clean and the tests are green, the change merges on its own and the ticket closes. If the review finds something serious, the PR is rejected with a clear written reason and looped back to the build station for a fix. This is the "dependable to us" behavior: the system moves work forward by itself when it is safe, and stops itself when it is not. Full mechanics in **08-ai-review-and-auto-merge.md**.

## Station 8 · Watch (self-healing)

Once code is live, a monitoring layer watches for real errors from real users. When a bug surfaces, the system automatically opens a ticket with the error, the likely cause, who is affected, and a first guess at the fix, then feeds that ticket straight back to the top of the line. The loop closes: bugs become tickets become fixes without anyone having to notice and file them by hand. Full mechanics in **09-self-healing-bugs.md**.

## The shape of it

Read the whole thing top to bottom and the pattern is clear: humans supply judgment (what to build, which design, is this good enough), and the machine supplies labor (writing, testing, reviewing, shipping, watching). The gates are what make it trustworthy. Work only advances through a gate it has passed, so a weak idea, a bad design, or broken code physically cannot reach production. The line is autonomous, but it is not unsupervised. It supervises itself.

## Where the creativity compounds

A few moves turn this from a nice diagram into something genuinely powerful:

**Run the line at night.** Once tickets are well shaped, the build and review stations can run unattended in a loop, working through the backlog while the team sleeps. Morning brings a stack of green, reviewed pull requests ready to merge.

**Let the line feed itself.** The watch station files bugs, the bugs become tickets, the tickets get built and reviewed and merged. Over time a meaningful share of maintenance work flows through with no human origination at all.

**Make the line teach itself.** Every rejected review and every real bug is a lesson. Fold each one back into the rules, and the same mistake never returns. The pipeline gets more dependable every week on its own, which is the real long game here: not a tool the team operates, but a system that quietly gets better while they focus on what to build next.
