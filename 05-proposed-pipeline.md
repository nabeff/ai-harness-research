# The Rollout

The vision is big, so the way to reach it is small steps that each stand on their own. This page is the practical plan: what gets built, in what order, and who owns each piece. Nothing here needs to land all at once. Each step makes the next one cheaper.

## The target picture

```
   PEOPLE (supply judgment)              THE HARNESS (devs own and maintain)
   speak an idea                         CLAUDE.md per repo
   pick a design            ┌─────────┐  guardrail hooks
   say "good enough"  ─────▶│ HARNESS │◀ pipeline skills
                            │ the AI  │  connections: tickets, design, data
                            │  layer  │  reviewer agents
                            └─────────┘  auto tests and branch protection
        │                        │
        ▼                        ▼
   a clean pull request ──▶ reviewed and merged ──▶ live
```

## What the devs build (the harness)

**Project memory per repo.** A `CLAUDE.md` in each repository holding the conventions, build commands, and gotchas for that codebase, kept short and owned by whoever owns the repo. A lot of this already exists in the team's notes and just needs to be written down in one place. The moment it is, a whole class of repeated mistakes stops happening.

**The hard guardrails.** A small set of enforced rules that block the genuinely dangerous actions: touching secrets, deleting things, shipping straight to production, destructive database commands. These run automatically and cannot be bypassed. Start with a handful and add more as the team learns what needs walling off.

**The connections.** Wire the agent to the ticket board, the design tool, and a read-only view of the data. Once connected, someone can say "build the thing described in this ticket" and the agent pulls it directly, and design work can reference the real design system so the output matches the brand.

**The pipeline skills.** The reusable playbooks a person invokes: interview me about my idea, write the spec, break it into tickets, build it test-first. These are adapted from proven public versions rather than written from scratch.

**The reviewer and the backstop.** A fresh-eyes reviewer agent that runs on every change, plus branch protection so nothing reaches the main line without passing the gate. This is the final wall.

**Package it.** Bundle all of the above so the whole team installs it with one command and gets every update automatically.

## What a person actually does

```
 1 · ALIGN     describe the idea, answer the agent's questions until it is clear
 2 · SPEC      confirm the written spec in plain language
 3 · SLICE     the work is split into small, ordered tickets
 4 · BUILD     the agent builds one ticket at a time on a safe branch
 5 · REVIEW    tests run and a fresh reviewer checks the work
 6 · SHIP      clean work merges; anything sensitive routes to a person
```

The one discipline that makes it work: keep tickets small. A ticket like "add one field and its form" is right-sized. A ticket like "build the whole notifications system" is too big and gets broken down first. Small tickets are what let the agent finish each one cleanly.

## Bringing it in, step by step

**Start with one repo and one person.** Pick the most visible product surface and one pilot user. Prove the loop there before spreading it.

**Stand up the minimum.** Write the first project-memory file from existing notes, add the handful of critical guardrails, confirm branch protection is on, and wire the ticket and design connections.

**Run one real feature through it.** The pilot user builds one small, real thing end to end while the devs watch and resist the urge to touch the code. What breaks becomes the next round of rules.

**Grow it on autopilot.** From then on the harness improves itself through use. Every mistake becomes a rule, every repeated playbook becomes a skill, every recurring must-happen becomes an enforced check. Once it is steady on the first repo, copy it to the others. Once tickets are reliably well shaped, let the build and review loop run unattended overnight.

**Turn up the autonomy.** Begin with a human clicking merge, move to automatic merging on low-risk work once the reviews prove trustworthy, and expand from there. The dial is always in the team's hands.

## Who owns what

| Piece | Suggested owner | Effort |
|---|---|---|
| Project-memory file per repo | the owner of that repo | small, mostly porting notes |
| Hard guardrails (block secrets, destructive commands, test gates) | one senior, security-minded dev | medium |
| Pipeline skills (interview to tickets) | one dev paired with the pilot user | medium |
| Connections (tickets, design, read-only data) | whoever owns infrastructure | medium |
| Reviewer agent and the merge gate | a backend or infra dev | small to medium |
| Packaging it for one-command install | a dev champion | small |
| Onboarding the first user and writing their playbook | a dev champion | medium |

## How we know it is working

- Work built by non-developers that ships without a developer redoing it
- Bugs from that work reaching production, the target is near zero, the gates hold
- Developer time spent cleaning up after others, which should fall toward zero
- Time from idea to shipped for a person-driven feature
- The number of rules and checks the system has learned, which is the harness compounding

## A few things to settle early

- Confirm the final wall is real: branch protection and required passing tests on the main line. If it is not on yet, that comes first.
- Decide the first pilot: which person, which small feature.
- Decide whether the harness lives as one shared package plus per-repo memory files, which is the recommended shape.
- Run a quick test of design-to-code fidelity on the main UI surface before promising pixel accuracy, so expectations match reality.
