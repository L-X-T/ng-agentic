# Model

Every agent runs on a model, so the first decision is which model does which job. The answer is not
one model for everything: planning, implementing and reviewing ask for different strengths, and the
split between them outlives every release. When a new version arrives, swap it in – the roles stay
the same.

This chapter follows the [Model section of the guide](https://agentic-software.io/agentic#model) and
turns it into a decision you write down for your own project.

## Table of Contents

- [One model per role](#one-model-per-role)
- [Why this split](#why-this-split)
- [Effort is part of the configuration](#effort-is-part-of-the-configuration)
- [Subscription or API prices](#subscription-or-api-prices)
- [Roles stay, versions change](#roles-stay-versions-change)
- [Where the routing lives](#where-the-routing-lives)
- [Using this in the workshop](#using-this-in-the-workshop)

## One Model per Role

| Role                         | What it needs                                   | Pick as of November 2026   |
| ---------------------------- | ----------------------------------------------- | -------------------------- |
| Planning and orchestrating   | The strongest model you have                    | Fable 5.2 at medium effort |
| Implementing                 | Strong, fast, precise in following instructions | Opus 5.5                   |
| Reviewing                    | Models that did not write the code              | Three, see below           |
| Research and non-coding work | Good at reading, searching and summarizing      | Gemini 4 Neon              |

A review takes three models, one per vendor:

- Claude Fable 5.2
- Gemini 4 Neon
- GPT-6.2 Sol

Opus 5.5 wrote the code, so it does not review it. Fable 5.2 plans and orchestrates, but its review
seat is a fresh agent that never saw the conversation that wrote the change – it gets the diff and
the brief, nothing else.

The picks are one person's daily practice, not a benchmark. Take the roles, then fill in the models
you can actually use.

## Why This Split

- **Planning, architecture and orchestration get the strongest model.** A wrong assumption in the
  plan costs more than any token: every later step builds on it.
- **The implementer has to be strong, fast and precise in following instructions.** It produces the
  diff a human reviews, so obedience to the plan and the project rules counts more than brilliance.
- **A review is worth most when it comes from a model that did not write the code.** An author
  rarely finds its own blind spots. [Part 2 of chapter 6](06-PROMPT-AND-REVIEW.md#part-2--reviewing)
  turns that into a practice, and the [`review-council`](.agents/skills/review-council/SKILL.md)
  skill into a procedure.

With a single model you still have all the roles. Use a fresh session for the review and record that
author and reviewer are the same model – that is a limit of the result, not a reason to skip the
review.

## Effort Is Part of the Configuration

A model at low effort and the same model at high effort are two different workers. Whenever you
record what you ran, record both: the exact model and its effort level. "The agent got it wrong" is
only a useful observation when you can say which configuration got it wrong.

More effort is not automatically better. It costs time and tokens, and for mechanical work it buys
nothing. Compare on your own tasks before you settle – chapter 8,
[Compare two configurations](08-REFACTORING-AND-ADOPTION.md#compare-two-configurations), shows how to
do that without fooling yourself.

## Subscription or API Prices

For people, flat subscriptions are the default recommendation: the cost is predictable, and nobody
hesitates before asking for a second review. As soon as you pay API prices – in a pipeline, or
without a subscription – the cheaper tier becomes interesting: in the guide's own bench, Sonnet 5.5
reached 94% of the Opus score for a fifth of the cost.

Chapter 8, [What it costs](08-REFACTORING-AND-ADOPTION.md#what-it-costs), covers the economics in depth,
including spend caps for anything that runs unattended.

## Roles Stay, Versions Change

Model names in this chapter will be outdated before the workshop material is. That is fine: the
table has two stable columns and one that moves. When a new model arrives:

1. Swap it into the role it fits.
2. Re-run a task you know well and compare the result against the previous configuration.
3. Check whether your instructions still earn their place – a stronger model may no longer need a
   rule that the previous one did. Chapter 8,
   [Where this is heading](08-REFACTORING-AND-ADOPTION.md#where-this-is-heading), explains why
   instruction files shrink over time.

## Where the Routing Lives

Write the routing where the harness reads it, not into a chat message. In this repository:

- [`.claude/CLAUDE.md`](.claude/CLAUDE.md) holds the model routing for Claude Code.
- [`.opencode/OPENCODE.md`](.opencode/OPENCODE.md) and [`opencode.json`](opencode.json) hold it for OpenCode.
- [`AGENTS.md`](AGENTS.md) holds none of it: that file is what every tool reads, and routing differs
  per harness.

Both harness files follow the table above: Fable 5.2 plans and orchestrates, Opus 5.5 implements, and
Fable 5.2, Gemini 4 Neon and GPT-6.2 Sol review. Codex has no routing file here – it reads
`AGENTS.md` and takes model and effort from your own Codex configuration.

## Using This in the Workshop

Work through [Lab 01 – Model](labs/01-model.html) right after
[Lab 00](labs/00-getting-started.html): fill in your role table, set and record the configuration of
your session, compare two configurations on one small task, and write the routing down.
