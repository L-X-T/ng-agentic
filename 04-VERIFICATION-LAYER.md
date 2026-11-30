# Verification Layer

An agent is only as good as the signals it can check its work against. Without verification the agent
guesses whether its change works – and you find out in review. With verification it corrects itself
before a human sees the diff.

This chapter follows the
[Verification layer section of the guide](https://agentic-software.io/agentic#verification-layer). The
commands and the evidence rules of this workspace are in the
[verification contract](VERIFICATION.md).

## Table of Contents

- [The eight layers](#the-eight-layers)
- [Machines first](#machines-first)
- [From written rule to check](#from-written-rule-to-check)
- [The feedback loop](#the-feedback-loop)
- [The layers of this workspace](#the-layers-of-this-workspace)
- [What a result proves](#what-a-result-proves)
- [Using this in the workshop](#using-this-in-the-workshop)

## The Eight Layers

Each layer stops what the layers before it cannot see. They are roughly ordered by what an answer costs:

| #   | Layer                     | Answers in    | Stops                                  |
| --- | ------------------------- | ------------- | -------------------------------------- |
| 1   | Standards and style guide | before code   | Problems that never get written        |
| 2   | Prettier                  | instantly     | Formatting noise                       |
| 3   | ESLint and Stylelint      | seconds       | Code that breaks a written rule        |
| 4   | Build                     | minutes       | Types and templates that do not fit    |
| 5   | Unit tests                | seconds       | Wrong results in pure logic            |
| 6   | E2E tests                 | minutes       | Wrong behavior in a real browser       |
| 7   | Review council            | minutes       | Defects and scope drift the tools miss |
| 8   | Human review              | hours to days | What only people can judge             |

![The eight verification layers, from standards and style guide to the review council and human review](scripts/verification-layer/verification-layer-layers.png)

The figure is an example: the layers of a typical TypeScript project with Stylelint, Playwright or
Cypress and pull requests. The places are the same in every project; the tools in them differ.

The two reviews are separate layers because they answer at different times. The **review council**
answers in minutes: three models – Claude Fable 5.2, Gemini 4 Neon and GPT-6.2 Sol – review and score
the same diff before the first push, and the author decides on every finding. The **human review**
answers in hours to days: a person reads the pull request and judges what only people can judge –
intent, API design, what the change means for its users. Whether every change needs it is the team's
decision, based on the trust it has built.

## Machines First

What a linter finds, no human should have to look for. Two consequences:

- **Order the checks by speed.** The agent runs the fast layers after every change and the slow ones
  before it reports back. A formatting difference must never reach a reviewer.
- **Move recurring findings up.** When review keeps finding the same kind of problem, it belongs in
  an earlier layer: a lint rule, a type, a test. Review stays for intent, design and everything a tool
  cannot judge – see chapter 6, [Let the machines go first](06-PROMPT-AND-REVIEW.md#let-the-machines-go-first).

The first layer is the odd one: standards and a style guide run nowhere. They work before the code
exists, by telling the agent what good looks like. [Chapter 5](05-INSTRUCTIONS-AND-SKILLS.md) writes
them.

## From Written Rule to Check

A written rule and a check are not the same thing. Some rules have a tool behind them; others rely on
review alone. Knowing which is which tells you where an agent can correct itself and where only a
person will notice:

![From written rule to check: coding standards and style guide documents mapped to the tools that enforce them](scripts/verification-layer/verification-layer-rule-to-check.png)

In the example, eight of twelve style-guide documents have a tool behind them, and four rely on review
alone. Draw the same map for your project: every dashed line is a place where a rule is only as
strong as the reviewer's attention.

## The Feedback Loop

The same layers seen from the agent's side: every check that fails sends the change back to the agent,
and the further out a check sits, the later its signal arrives and the more a fix costs:

![The feedback loop: a task passes the standards, the agent writes the change, and every check sends a failure back to the agent in three loops](scripts/verification-layer/verification-layer-feedback-loop.png)

- **Inner loop – the agent alone.** Prettier, lint, build, unit tests and E2E tests answer with a
  file, a line or a screenshot. The agent fixes and runs the check again; nobody has to look. This
  is the done checklist of [`CODING_STANDARDS.md`](CODING_STANDARDS.md#verification).
- **Middle loop – agents review, the author decides.** The review council sends back scored findings,
  checked against the code. The author decides fix or decline on each one, for at most three rounds.
- **Outer loop – people.** The human review answers with comments on the pull request. The agent can
  draft the fix and the reply; the author decides and answers.

The more the inner loop catches, the less of a person's attention the outer loops cost.

All three figures are generated by
[`scripts/verification-layer/build.py`](scripts/verification-layer/build.py); the page
[`verification-layer.html`](scripts/verification-layer/verification-layer.html) next to it shows them
with hover tracing.

## The Layers of This Workspace

| Layer                     | Here                                                                                   | Runs at                         |
| ------------------------- | -------------------------------------------------------------------------------------- | ------------------------------- |
| Standards and style guide | [`CODING_STANDARDS.md`](CODING_STANDARDS.md), `style-guide/`                           | read before every task          |
| Prettier                  | `pnpm format`, `pnpm exec prettier --check .`                                          | commit hook, contract           |
| ESLint                    | `pnpm lint`                                                                            | commit hook, contract           |
| Build                     | `pnpm build`                                                                           | contract                        |
| Unit tests                | `pnpm test --watch=false` (Vitest)                                                     | contract                        |
| E2E tests                 | Playwright, from the `demo` checkpoint on – run explicitly against the app you started | when a task needs browser proof |
| Review council            | the [`review-council`](.agents/skills/review-council/SKILL.md) skill, three models     | before the first push           |
| Human review              | a person, see [chapter 6](06-PROMPT-AND-REVIEW.md#part-2--reviewing)                   | before every commit             |

`pnpm workshop:check` is the contract: it runs build, lint, the Prettier check and the unit tests
independently, records each exit status and fails when any of them fails. It repairs nothing –
repair and verification are separate operations. The commit hook (Husky and lint-staged) formats and
fixes the staged files, so drift never lands as noise in a later commit.

The [README](README.md#feedback-loops) describes the same loops from the agent's point of view:
linting, building, serving, the Chrome debugger and e2e tests.

## What a Result Proves

A green check proves what it checks and nothing else. A build proves that types and templates fit,
not that the requested behavior exists; an agent review is another set of findings, not an approval.
The table in the [verification contract](VERIFICATION.md#what-a-result-proves) lists what each kind of
evidence proves and what it does not. An unavailable runner is an outstanding check, not a pass.

## Using This in the Workshop

Work through [Lab 04 – Verification Layer](labs/04-verification-layer.html): add Prettier, ESLint and
the pre-commit hook to your project, then map your own eight layers and watch one of them stop a
defect you planted.
