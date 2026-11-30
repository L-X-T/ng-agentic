# Refactoring and Adoption

The last chapter takes the machinery out of the exercise and into your own code and your own team.

Part 1 applies everything so far to the hardest everyday case – legacy Angular code – with a
repeatable 7-step blueprint. Part 2 steps back: what all of this costs, how it reaches your team and
your monorepo, and what the next model generation changes.

## Table of Contents

- [Part 1 – Refactoring Legacy Angular](#part-1--refactoring-legacy-angular)
  - [Live path and advanced path](#live-path-and-advanced-path)
  - [Why refactor (and why it pays off with AI)](#why-refactor-and-why-it-pays-off-with-ai)
  - [What "good" looks like – the target](#what-good-looks-like--the-target)
  - [Before you start: guardrails & the gauntlet](#before-you-start-guardrails--the-gauntlet)
  - [The 7-step blueprint](#the-7-step-blueprint)
    - [1. Analyse](#1-analyse)
    - [2. Declutter (Entschlacken)](#2-declutter-entschlacken)
    - [3. Update (NG Update)](#3-update-ng-update)
    - [4. Modernize (Modernisieren)](#4-modernize-modernisieren)
      - [Choose reactivity by responsibility](#choose-reactivity-by-responsibility)
    - [5. Type (Typisierung)](#5-type-typisierung)
    - [6. Refactor](#6-refactor)
    - [7. Review](#7-review)
  - [Using the `ng-refactor` skill](#using-the-ng-refactor-skill)
  - [A path from legacy to modern](#a-path-from-legacy-to-modern)
  - [Hands-on lab](#hands-on-lab)
  - [References](#references)
- [Part 2 – Adoption and Outlook](#part-2--adoption-and-outlook)
  - [What you built](#what-you-built)
  - [What it costs](#what-it-costs)
  - [Compare two configurations](#compare-two-configurations)
  - [Bringing it to your team](#bringing-it-to-your-team)
  - [Scaling beyond one app](#scaling-beyond-one-app)
  - [Where this is heading](#where-this-is-heading)
  - [Further todos: your first week](#further-todos-your-first-week)
- [Using this in the workshop](#using-this-in-the-workshop)

## Part 1 – Refactoring Legacy Angular

A practical guideline for turning dusty, legacy Angular components into small, modern,
signal-based ones – **with the help of AI** – without losing control of the result. It is built
around a repeatable **7-step blueprint** and the [`ng-refactor`](.agents/skills/ng-refactor/SKILL.md)
agent skill that drives it. `ng-refactor` orchestrates the refactoring flow; Angular updates and
official migration schematics are handled through [`ng-migrate`](.agents/skills/ng-migrate/SKILL.md).

> The future is **agentic refactoring**: let AI do the hard work to improve and modernize your
> Angular workspaces – one small, verified step at a time. The architecture decisions stay human.

### Live path and advanced path

The [30-minute booking-summary exercise](labs/cases/refactoring/README.md) is the required live path.
It has six characterization tests and a small, behavior-preserving state refactor. Its explicit
synchronization debt is intentional teaching code. The full legacy table remains available for
the advanced seven-step exercise after class.

The live checkpoint is one verified, reviewed improvement. Completing a workspace upgrade and
a full table migration is the extended outcome, not the definition of completing the session.

### Why refactor (and why it pays off with AI)

Over the years, components collect features, special cases, and workarounds. Responsibilities
blur between UI, state, and business logic; readability drops and every change gets riskier;
teams get used to bad code instead of questioning it. Typical symptoms of a **dusty** component:

- Old Angular patterns that were never modernized (`*ngIf`, `@Input()`, `ngClass`, …).
- 400 to 800 (or more) lines of code in a single file.
- Many lifecycle hooks (`ngOnChanges`, …) and hard-to-trace side effects.
- Unclear symbol naming, AI-generated cruft, and missing structure.
- Complex view templates with too much logic, and unkempt stylesheets full of redundancy.

That costs you a high mental load on every change, error-prone edits and regressions, slow
development even with experienced teams, and difficult onboarding. **And it is not only expensive
for humans – bad code is harder for an AI agent to grasp, which produces more misunderstandings
and hallucinations.** Good names, small functions, and clear types reduce both. Clean code is the
prerequisite that lets AI accelerate the rebuild safely.

### What "good" looks like – the target

The goal is not "use AI"; it is a clear picture of a clean, modern Angular component, and a
repeatable way to get there:

- **Small, clearly focused components** with one recognizable main responsibility.
- **Signals, `computed()` state, and lean templates** replace implicit side effects.
- **Strict types** – no `any`; precise, well-named inputs and outputs.
- **Modern Angular** – `inject()`, standalone, native control flow, `OnPush`, zoneless.
- **Rules from the style guide, ESLint, and team conventions** make quality reproducible.

Reusable details for this target live in the skill's references:
[clean code & structure](.agents/skills/ng-refactor/references/clean-code-and-structure.md) and
[modern Angular](.agents/skills/ng-refactor/references/modern-angular.md).

### Before you start: guardrails & the gauntlet

These are what separate a safe refactoring from "AI slop". They hold for **every** step.

**AI guardrails**

- **Treat the agent like a junior.** Review every change before commit. A step is done when a
  human has read the diff – not because the agent said so.
- **No big-bang rewrite.** Only small, readable intermediate steps that can be reviewed and
  verified.
- **Every change must earn its keep** (_Umbau-Nutzen_): each edit delivers **less complexity**,
  **clearer responsibility**, or **modernization**. If it delivers none, don't make it.
- **Preserve meaning.** Never delete existing comments or domain logic; behavior-preserving
  refactors must not change behavior.
- **Plan first, then implement.** Ask the agent to plan and raise clarifying questions _before_
  it touches code – the interactive prompting level from [`06-PROMPT-AND-REVIEW.md`](06-PROMPT-AND-REVIEW.md#part-1--prompting--context).
- **Git discipline.** Start from a clean working tree, checkpoint after each step, and commit it
  yourself – the agent never stages or commits for you.

> **Pre-commit hook vs. red baseline.** This workspace's pre-commit hook runs `lint-staged`
> (`eslint --fix` + Prettier) on staged files. While a legacy file still carries lint errors, a
> checkpoint commit touching it will be partially auto-fixed and then **blocked** by the remaining
> errors. Commit early checkpoints with `git commit --no-verify` and let the hook take over again
> once the verification matrix is green.

**The verification matrix** – run every command independently after each step:

```bash
pnpm build
pnpm lint
pnpm exec prettier --check .
pnpm test --watch=false
```

These are non-mutating checks. Running them independently ensures a known-red lint baseline does
not suppress the formatting and test results. Use `pnpm lint --fix` or `pnpm format` deliberately
during an implementation step, then rerun the complete matrix. (`--watch=false` makes the test leg
terminate instead of entering vitest's interactive watch mode.)

On a normal project, do not proceed until the verification matrix is green. On a deliberately dusty fallback
such as this workspace, Analyse may reveal a red baseline because lint debt is the exercise and the
legacy table has no tests (the booking-summary exercise and the app shell do). Record those failures, add or restore a behavior safety net before production
refactoring, and make each later checkpoint either green or clearly no worse than the documented
baseline.

The intentional debt in this workspace is wider than lint: to host the legacy table, the app
deliberately runs **zone-based change detection** (the `zone.js` polyfill and
`provideZoneChangeDetection()` in `src/app/app.config.ts` – an explicit exception to
the zoneless rule, documented in [`CODING_STANDARDS.md`](CODING_STANDARDS.md)) and carries **relaxed build budgets** in
`angular.json`. It also imports the commercially licensed `ag-grid-enterprise` package without a
licence key, so the `/table` demo prints AG Grid's licence warning and watermark – accepted for the
exercise, never for production – and keeps `useDefineForClassFields: false` in `tsconfig.json`,
carried over from the imported table's original configuration and revisited in the bonus round.
The legacy table components are explicitly pinned to
`ChangeDetectionStrategy.Eager` – the v22 name for the former default (CheckAlways) semantics,
and exactly what `ng update` pins on existing components so their behavior doesn't change (only
newly written components get the OnPush default). The exercise's core target is moving them to
`OnPush` – by deleting the `Eager` pin, not by writing `OnPush` explicitly, since it is the v22
default and the style guide says not to set it: a real behavioral change, because Eager components are checked on every zone tick
(the DOM only updates where bindings changed) while OnPush components are checked only after
signal changes, input changes, events, and explicit notifications such as `markForCheck` or
`AsyncPipe` – which is why the signal migration and this switch belong together. Restoring zoneless and tightening the budgets back towards the Angular defaults
(500 kB / 1 MB initial, 4 kB / 8 kB per-component styles) are the bonus round, not the core
definition of done: legacy code tends to lean on zone-driven timing – third-party libraries,
implicit `setTimeout` re-renders, tests that wait for the zone to settle – so the jump to
zoneless only becomes safe once every state change notifies Angular, which is what the signal
migration and OnPush deliver (OnPush is recommended for zoneless, not strictly required).

Two dependency holds belong to the same debt: the AG Grid packages stay on the 31.x line because later majors remove `columnApi`, `getModel()` and `setQuickFilter()`, which the legacy table still calls, and `@ng-select/ng-select` stays at 23.6 because 23.7 moves the dropdown panel into a CDK overlay that the table's component-scoped styles no longer reach, and from 23.9 on the non-searchable selects no longer open on click. Upgrading either is part of the refactoring exercise, not of workspace maintenance; the rest of the workspace tracks the latest versions.

The linter is your checklist: it flags `max-lines: 400`, `complexity`,
`@typescript-eslint/no-explicit-any`, `explicit-function-return-type`, `sort-imports`,
`prefer-const`, and the Angular best-practice rules (`prefer-signals`, `prefer-standalone`,
`prefer-control-flow`, `prefer-self-closing-tags`, …).
Several of these are error-level in this workspace, so `pnpm lint` exits red until the legacy table
is fixed (84 errors and 109 warnings at this commit) – the job is to drive both counts to zero,
comparing rules and locations against the recorded baseline rather than totals.

**Setup this assumes** is the agentic quality frame from
[Lab 04](labs/04-verification-layer.html) and [Lab 05a](labs/05a-instructions.html): Prettier + ESLint, [`CODING_STANDARDS.md`](CODING_STANDARDS.md) and [`AGENTS.md`](AGENTS.md) with the project's
rules, the Angular MCP for current docs, and the secret-deny rules in `.claude/settings.json` that reduce accidental secret reads – a guard, not a security boundary; see
[Hardening the Harness](07-WORKFLOWS.md#hardening-the-harness). If any of these are missing, set them up first.

### The 7-step blueprint

The blueprint is a default order with explicit dependencies. Verify each checkpoint against the
recorded baseline. Update before adopting unavailable APIs; tighten boundary types before a migration
when those types are needed to preserve behavior. Record justified ordering changes in the plan.

| #   | Step                          | What it does                                                                |
| :-- | :---------------------------- | :-------------------------------------------------------------------------- |
| 1   | **Analyse**                   | Read the code, name the one responsibility, catalog symptoms, write a plan  |
| 2   | **Declutter** (Entschlacken)  | Delete dead code, unused members, redundant SCSS – pure subtraction         |
| 3   | **Update** (NG Update)        | Use ng-migrate to update Angular so modern APIs and migrations exist        |
| 4   | **Modernize** (Modernisieren) | Use ng-migrate for schematics; then replace hooks, OnPush (zoneless: bonus) |
| 5   | **Type** (Typisierung)        | Replace `any` with explicit types – the first lever in legacy code          |
| 6   | **Refactor**                  | Split functions, extract shared logic, enforce SRP, reorder members         |
| 7   | **Review**                    | Read top-to-bottom; confirm the gains; a human approves every change        |

The full, per-step reference (actions, prompt shapes, exit checks) is in
[`references/blueprint.md`](.agents/skills/ng-refactor/references/blueprint.md).

#### 1. Analyse

Understand the component and write a plan – **change nothing yet**. Read the `.ts`, `.html`,
`.scss`, and existing specs or e2e tests together; name the single responsibility it should have; catalog the
symptoms (size, lifecycle hooks, `any`, old patterns, template logic, duplication, naming); and
map the contract (inputs, outputs, injected services, template bindings). Establish a **safety
net** – refactoring without tests is gambling, so confirm an existing behavior test or add one
before production edits. If build, lint, or test starts red, record the exact failures as the
baseline before making production changes.

_Exit check:_ a written plan, answered questions, a behavior safety net, and a baseline that is
green or explicitly documented as red before production code changed.

#### 2. Declutter (Entschlacken)

Pure subtraction, lowest risk first. Delete dead code, unused imports and members, and
commented-out blocks – **but keep** meaningful comments and domain logic – and drop redundant SCSS.

_Exit check:_ only live code remains, behavior is unchanged, gauntlet green. A small, obviously
safe diff.

#### 3. Update (NG Update)

A **workspace-level** step – run once, not per component. Bring Angular and dependencies up to
date so the modern APIs and migration schematics you need actually exist, and let the version's
automatic migrations run.

Delegate Angular package updates and automatic version migrations to
[`ng-migrate`](.agents/skills/ng-migrate/SKILL.md). In this blueprint, `ng-refactor` decides that
the workspace update belongs in the plan; `ng-migrate` owns the concrete update command, clean-tree
preflight, automatic migrations, gauntlet, and checkpoint.

Keep Angular current – at least twice a year for majors, ideally every couple of months for
minors – and address security while versions move (CSP, Trusted Types, and especially 3rd-party
packages).

_Exit check:_ Angular is current, automatic migrations applied and reviewed, gauntlet green.

#### 4. Modernize (Modernisieren)

Adopt modern Angular. Prefer Angular's **official** migration schematics over hand-edits – they
rewrite deterministically and update every reference. Delegate them to the
[`ng-migrate`](.agents/skills/ng-migrate/SKILL.md) skill, **one migration per checkpoint**:
standalone, control flow (`@if` / `@for` / `@switch`), `inject()`, signal
`input()`/`output()`/queries, self-closing tags, `ngClass`/`ngStyle` → bindings, lazy routes,
unused-import cleanup.

Then do what the schematics don't:

- **Replace lifecycle hooks.** Move setup into field initializers / the `constructor`; use
  `takeUntilDestroyed()` for manual subscriptions; derive with `computed()` what `ngOnChanges` used
  to recompute; keep `effect()` and the render callbacks (`afterNextRender()`, `afterEveryRender()`,
  `afterRenderEffect()`) for synchronizing with imperative, non-reactive APIs in place of
  `ngAfterViewInit` – see the table below. Best of all: no hook.
- **OnPush** (zoneless as the bonus round), `computed()` for derived state, and signal-based data binding
  (`input` / `output` / `model`). Reach for `SignalStore` only when you genuinely need shared
  state, and use Signal Forms via [`ng-forms`](.agents/skills/ng-forms/SKILL.md).

_Exit check:_ chosen migrations applied (each gauntlet-green and checkpointed), no replaceable
lifecycle hooks remain, component is OnPush.

##### Choose reactivity by responsibility

| Existing responsibility                      | Candidate                                  | Evidence before replacing                             |
| -------------------------------------------- | ------------------------------------------ | ----------------------------------------------------- |
| Read-only value derived from state           | computed()                                 | Input changes and empty states still render correctly |
| Editable state with a changing source        | linkedSignal() when appropriate            | Reset and user-edit semantics are specified           |
| A user action                                | Event handler                              | Action runs once per interaction                      |
| Synchronize with an imperative widget        | effect() or an appropriate render callback | Readiness, timing and cleanup are covered             |
| React differently to previous/current values | Explicit transition logic                  | Previous-value behavior remains tested                |

Do not replace a hook with an effect solely to remove the hook. Angular recommends derived state
for derivations and effects for appropriate synchronization with non-reactive APIs.
See [Angular effects guidance](https://angular.dev/guide/signals/effect). The live exercise demonstrates
that modern syntax can still carry unnecessary synchronization.

#### 5. Type (Typisierung)

Strict typing makes contracts explicit; move boundary typing earlier when a migration depends on it. Replace fuzzy types with explicit ones:
every return type and parameter type, `unknown` over `any`, `type` over `interface`. Extract
small, precisely-named types – each non-trivial one in its own file – and type inputs and outputs
precisely.

_Exit check:_ no `any` remains, zero `no-explicit-any` and `explicit-function-return-type`
warnings in the lint output, gauntlet green.

#### 6. Refactor

Now the structural work, in small reviewable diffs:

- **Shrink functions.** Big event handlers mix validation, mapping, state update, and UI side
  effects. Describe the flow first, then cut it into small intent-revealing functions
  (`buildRequest`, `validateInput`, `updateSelection`).
- **DRY.** Lift shared logic into services, directives, pipes, utils, or sub-components.
- **Single Responsibility + Rule of One.** Split an oversized component into smaller focused ones;
  each thing gets its own file; keep each ≤ ~400 LoC.
- **Structure over chance.** Reorder members to the canonical order and keep the class readable
  top-to-bottom; thin the template (logic → `computed()`/methods, cyclomatic complexity ≤ 10);
  prefer `private`, `readonly`, `const`.

_Exit check:_ one responsibility per unit, no file > ~400 LoC, small named functions, a logic-light
template, each diff gauntlet-green and checkpointed.

Assess structural changes by ownership and the next likely edit. A 380-line component plus three
thin forwarding services can be harder to understand than one cohesive component. File size is a
house-style signal, not proof of better architecture. Explain which state or responsibility moved,
why the new owner is correct, and whether callers need fewer assumptions.

#### 7. Review

Read the result top-to-bottom as if onboarding to it fresh. The general review practice – explicit
scopes, the two passes, verifying findings before acting – is covered in
[`06-PROMPT-AND-REVIEW.md`](06-PROMPT-AND-REVIEW.md#part-2--reviewing), and the [`code-review`](.agents/skills/code-review/SKILL.md) skill
can dispatch an independent reviewer; this checklist adds the refactoring-specific gains check.
Confirm one clear responsibility and canonical member order; no `any`, small named functions, no
file > ~400 LoC, OnPush, no unexplained lifecycle or synchronization logic; comments and domain logic intact; tests
green **and still meaningful**; and that each change delivered a real gain. Summarize what changed
and **why**, note follow-ups, and – for a large scope – hand off to
[`ng-review-architecture`](.agents/skills/ng-review-architecture/SKILL.md).

_Exit check:_ a human has reviewed the full diff, the gauntlet is green, the gains are written
down, and the change is committed by you.

### Using the `ng-refactor` skill

The blueprint above is encoded as the [`ng-refactor`](.agents/skills/ng-refactor/SKILL.md) agent
skill, so your AI agent can drive it for you. Start each step by pointing the agent at the skill
and the file, and let it plan before it edits:

```text
Follow the ng-refactor skill. We're on step N (<name>) for <path/to/component>.
Plan it, ask me anything unclear, then implement – small diffs only.
```

The skill ships three references the agent (and you) can lean on:

- [`blueprint.md`](.agents/skills/ng-refactor/references/blueprint.md) – the 7 steps in depth,
  with per-step prompts and exit checks.
- [`clean-code-and-structure.md`](.agents/skills/ng-refactor/references/clean-code-and-structure.md)
  – naming, KISS/DRY, Single Responsibility, the canonical member ordering, and a before/after
  example.
- [`modern-angular.md`](.agents/skills/ng-refactor/references/modern-angular.md) – the
  modern-Angular API mapping, the migration list, the Angular ESLint best-practice rules, and
  updates/security.

It **pairs with** [`ng-migrate`](.agents/skills/ng-migrate/SKILL.md) (Angular updates in step 3
and official schematics in step 4), [`ng-review-architecture`](.agents/skills/ng-review-architecture/SKILL.md) (deeper
review in steps 1 and 7), [`create-e2e-tests`](.agents/skills/create-e2e-tests/SKILL.md) (the
safety net in step 1), and the focused passes
[`ng-forms`](.agents/skills/ng-forms/SKILL.md),
[`ng-security`](.agents/skills/ng-security/SKILL.md),
[`ng-performance`](.agents/skills/ng-performance/SKILL.md), and
[`ng-accessibility`](.agents/skills/ng-accessibility/SKILL.md). See [`05-INSTRUCTIONS-AND-SKILLS.md`](05-INSTRUCTIONS-AND-SKILLS.md#skills) for
the full directory.

### A path from legacy to modern

For a whole legacy codebase, apply the blueprint at two altitudes – **once for the workspace, then
in a loop for each component** – and keep every change small and reviewed.

1. **Get the quality frame in place** (once). Prettier, ESLint with the modern Angular rules,
   `CODING_STANDARDS.md` and `AGENTS.md`, the Angular MCP, and the secret-deny rules – reproduce them via [Lab 02](labs/02-harness.html), [Lab 04](labs/04-verification-layer.html) and [Lab 05a](labs/05a-instructions.html).
   Without the gauntlet and the linter-as-checklist, the rest is unsafe.
2. **Update the workspace** (once – blueprint step 3). Use
   [`ng-migrate`](.agents/skills/ng-migrate/SKILL.md) to bring Angular and dependencies current and
   run the automatic migrations before touching individual components, so modern APIs exist.
3. **Pick a target and a safety net.** Start with a high-value, high-pain component. Add a
   behavior (e2e) test first so you can refactor fearlessly.
4. **Run the per-component loop** – steps 1, 2, 4, 5, 6, 7 – one component at a time, committing
   at every green checkpoint. Resist batching; small diffs are the whole point.
5. **Scale out.** Repeat component by component. Let the workspace-level migrations (step 3) ride
   along on each Angular update so the codebase keeps drifting towards modern instead of away from
   it.

Treat the agent's output like a junior's work throughout: review before each commit, and only keep
changes that reduce complexity, clarify responsibility, or modernize.

### Hands-on lab

Work the blueprint end-to-end on a real component in
[Lab 08a – Refactoring a Dusty Angular Component](labs/08a-refactoring.html). Run the required
30-minute [booking-summary exercise](labs/cases/refactoring/README.md) first, then continue with a dusty
component in your own project from [Lab 00](labs/00-getting-started.html). If you do not have a
legacy codebase available, use this workspace's `src/app/components/table/` feature or the
deliberately dusty example component at
[`L-X-T/ng-days-refactoring-ai`](https://github.com/L-X-T/ng-days-refactoring-ai).

This is the last technique part; the workshop closes with [Part 2 – Adoption and Outlook](#part-2--adoption-and-outlook) and
[Lab 08b – Adoption and Outlook](labs/08b-adoption.html), where you hold your project against your
[Lab 00](labs/00-getting-started.html) goal and plan what you take home.

### References

- Skill: [`ng-refactor`](.agents/skills/ng-refactor/SKILL.md) ·
  [SKILL.md](.agents/skills/ng-refactor/SKILL.md) ·
  [references](.agents/skills/ng-refactor/references/blueprint.md)
- Related skills: [`ng-migrate`](.agents/skills/ng-migrate/SKILL.md) · all skills in
  [`05-INSTRUCTIONS-AND-SKILLS.md`](05-INSTRUCTIONS-AND-SKILLS.md#skills)
- Project conventions: [`CODING_STANDARDS.md`](CODING_STANDARDS.md) · [`AGENTS.md`](AGENTS.md) ·
  [Angular Coding Style Guide](style-guide/style-guide.md)
- Official Angular guidance:
  [angular.dev/style-guide](https://angular.dev/style-guide) ·
  [angular.dev/reference/migrations](https://angular.dev/reference/migrations)
- Origin: Alexander Thalhammer's workshop _"Refactoring verstaubter Angular-Komponenten (mithilfe
  von KI)"_ (JavaScript & Angular Days).

## Part 2 – Adoption and Outlook

Seven chapters and the refactoring blueprint built the machinery; this part steps back from it. It sums up what you now have, adds the one topic the workshop has not
covered in depth yet – what all of this costs – and follows the setup out of the room: to your team, into
a monorepo, and into the next model generation. An outlook watches the **horizon**, and the
horizon moves; the point of this part is to know which parts of your setup move with it – and
which part never does.

### What You Built

You are not leaving with a bag of tips; you are leaving with a system whose parts reference each
other:

- A **model routing** – one model per role, written where the harness reads it
  ([`01-MODEL.md`](01-MODEL.md)).
- A **harness** you can inspect: what it loaded, which MCP servers it may call, and the secret-deny
  rules that keep files away from the model ([`02-HARNESS.md`](02-HARNESS.md)).
- **Threads and worktrees** – several agents that do not get in each other's way, and a way to see
  which one needs you ([`03-ORCHESTRATOR-APP.md`](03-ORCHESTRATOR-APP.md)).
- A **verification layer** – eight layers from the style guide to the human review, with ESLint +
  Prettier + hooks on every commit ([`04-VERIFICATION-LAYER.md`](04-VERIFICATION-LAYER.md)).
- **Instructions** where the repo is the prompt: `AGENTS.md`, `CODING_STANDARDS.md` and the
  [style guide](style-guide/style-guide.md) – conventions the agent reads from the repo instead of
  you repeating them in every prompt ([`05-INSTRUCTIONS-AND-SKILLS.md`](05-INSTRUCTIONS-AND-SKILLS.md)).
- A **skills library** ([`05-INSTRUCTIONS-AND-SKILLS.md`](05-INSTRUCTIONS-AND-SKILLS.md#skills)): repeatable processes packaged with evaluated selection and process boundaries.
- The **five-part prompt** – observation, goal, constraints, scope, check – and its three levels,
  from simple to grilling ([`06-PROMPT-AND-REVIEW.md`](06-PROMPT-AND-REVIEW.md#part-1--prompting--context)).
- The **two review passes** – correctness against requirements, then style-guide conformance –
  plus an independent agent reviewer ([`06-PROMPT-AND-REVIEW.md`](06-PROMPT-AND-REVIEW.md#part-2--reviewing)).
- The **workflow pyramid**, deciding how much structure belongs between the bookends
  ([`07-WORKFLOWS.md`](07-WORKFLOWS.md#part-1--human-in-the-loop-workflows)).
- The **autonomy ladder**, deciding how closely you watch
  ([`07-WORKFLOWS.md`](07-WORKFLOWS.md#part-2--autonomous-workflows)).
- The **7-step blueprint** for turning legacy code modern, one verified step at a time
  ([Part 1 – Refactoring Legacy Angular](#part-1--refactoring-legacy-angular)).

And one invariant ran through all of it: **every piece of agentic work opens with a prompt and
closes with your review and your approval – your commit in a live session; in an autonomous run,
your commit of the run's diff or your merge of its branch.** Workflows changed what happens between the bookends,
autonomy changed how closely you watch, refactoring gave the loop a domain – nothing ever moved
the bookends.

### What It Costs

The workshop optimized for quality; production also asks what quality costs. You will not find
real price numbers here – they decay faster than this document – but the decision structure holds
across providers and pricing revisions:

- **Flat subscription vs. token pricing.** A subscription buys predictability: a fixed monthly
  cost, generous interactive use, no meter anxiety while you prompt, grill, and review. That is
  the right default for humans working in the loop. Metered API pricing scales with what you run,
  which makes it the right shape for machines: CI jobs, PR bots, orchestrators, always-on agents –
  anything that consumes tokens while nobody watches the meter. A common setup is both:
  subscriptions for people, metered keys for pipelines – with caps on the metered side.
- **Evaluate configurations on your own tasks.** Use the same baseline and acceptance cases with two
  model/reasoning configurations. Record correctness, elapsed time, review time and repair attempts.
  A mechanical change can still have high impact; a model tier alone does not determine whether it
  is suitable. Repeat before making a reliability claim.
- **Autonomy multiplies spend.** [`07-WORKFLOWS.md`](07-WORKFLOWS.md#part-2--autonomous-workflows)
  already flagged it: orchestrators cost tokens and produce more output to review, parallel
  sessions share API quotas, and an always-on agent needs a cap on what it can spend. More workers,
  more iterations and longer runs multiply token throughput, so set the spend caps **before** you climb – not
  after the first surprising invoice.
- **Measure accepted outcomes.** Count useful reviewed changes, correct diagnoses, justified rejected
  proposals and evidence-backed blocker reports. Include human review and rework time. A large diff
  or low token count is not by itself a successful outcome.

Cost is only one axis of model choice. Data privacy, hosting constraints, and on-prem options are
the other – the [blog post series](https://www.angulararchitects.io/blog/best-llms-for-angular/)
linked from the README walks through both in depth.

### Compare Two Configurations

Use the [evaluation and adoption sheet](labs/cases/adoption.md). Keep the task, revision, harness,
tools and acceptance cases fixed. Change one model/reasoning configuration at a time. Record
unavailable usage information as unknown, and distinguish observations from estimates.

A worked arithmetic example, with fictional prices: configuration A costs €1.20 and needs 18 minutes
of review; B costs €2.40 and needs 6 minutes. At an assumed €60/hour of human time, those totals are
€19.20 and €8.40 before rework. Both must satisfy the acceptance cases before comparing cost.
These are invented exercise values, not provider prices or a purchasing recommendation.

Define where a runtime, retry or spending limit is enforced. An alert informs someone; it does not
stop spending. Record the behavior after a limit is reached and who can authorize a new run.

### Bringing It to Your Team

One person with a harness is faster; a team sharing a harness compounds. Everything you built in
chapters 1 to 5 was designed to be shared – it lives in the repo, not in your head:

- **`AGENTS.md` and the style guide are shared contracts.** Own them like code: they live in the
  repo, change via PR, and get reviewed like code. When an agent gets something wrong for one
  teammate, investigate whether the cause is discovery, a conflicting instruction, missing evidence or model behavior before proposing a shared rule change – the repo is the prompt, now at team
  scale.
- **Commit your skills.** `.agents/skills/` in the repository means every improvement to a skill
  reaches every teammate and every agent on the next pull. Review skill changes with the same care
  as code changes – a skill directs an agent's behavior across the whole team.
- **Decide which artifacts get committed.** Specs, plans, and ADRs from the
  [pyramid's](07-WORKFLOWS.md#part-1--human-in-the-loop-workflows) middle steps are cheap to keep and priceless six months later.
  Agree as a team what lands in the repo and where, so decision trails survive the session that
  produced them.
- **Agree on PR etiquette for agent-assisted work.** The human who opens the PR owns it – the same
  invariant, team-sized. "The AI wrote it" is never a defense in review; disclose agent
  involvement however your team prefers, but never let it diffuse accountability.
- **Onboard with the validation loop, not a lecture.** Instead of presenting the conventions, have
  a new teammate run [Lab 05a's](labs/05a-instructions.html#s3) experiment: ask an agent for a small
  feature with no API hints, then review the output against `AGENTS.md` and the style guide.
  Twenty minutes of that teaches how the harness works – and where it still leaks – better than
  any slide deck.

### Scaling Beyond One App

Nothing in this setup assumes a single-app workspace. If you work in an Nx monorepo, the same
pieces transfer directly:

- **Per-project instruction files.** Keep the workspace-wide rules in the root `AGENTS.md` and add
  nested instruction files for apps and libs with local conventions – check the chosen harness’s inheritance and precedence rather than assuming only the nearest file is read. Verify which root and nested instructions were loaded.
- **The Nx MCP server** gives the agent the project graph, generators, and targets as structured
  data instead of guesses – the monorepo counterpart of the `angular-cli` MCP's project list and
  targets used here.
- **`nx affected` is the gauntlet at scale.** Building, linting, and testing only what a diff
  touches keeps the verify-every-step discipline affordable across hundreds of projects.
- **Caching keeps agent feedback loops fast.** Local and remote caching benefit an agent iterating
  against checks exactly as much as they benefit you – a faster gauntlet means more iterations per
  run.

The concepts are workspace-shape-agnostic: the invariant, the pyramid, the ladder, and the
blueprint do not care how many projects your repository holds.

### Where This Is Heading

Models keep improving generation over generation – and your setup should expect that. The
[README](README.md#opinionated-agent-instructions) already warns that this `AGENTS.md` is tuned to
a specific model generation; treat that warning as a standing maintenance task, not a one-time
footnote:

- **Evaluate instructions before pruning or expanding them.** A new model may need different
  guidance, while domain rules and authority boundaries can remain essential. Use a saved task set
  and repeated checks to measure what changes behavior; avoid assuming shorter is always better.
- **Autonomy grows exactly as fast as your verification does.** The ceiling on how far you can
  climb the ladder is not the model – it is your tests, your lint, your e2e coverage, and your
  review capacity. Smarter models raise what is possible; only better checks raise what is safe.
- **Re-validate on every model generation.** When you adopt a new generation, re-run
  [Lab 05a's](labs/05a-instructions.html#s3) validation loop: ask for a feature with no API hints, review
  the output, and prune the rules the model no longer needs. Keep only the rules that measurably
  change the output.

The horizon moves – better models, shorter instruction files, longer leashes. The bookends don't:
whatever the next generation can do unattended, the prompt still opens the loop and your review
still closes it.

### Further Todos: Your First Week

The workshop sticks if the first week converts it into defaults. Five todos, each small:

- [ ] **Promote one convention** from this workshop into your own `AGENTS.md` – then validate it
      with Lab 05a's loop instead of trusting it.
- [ ] **Port one skill** (or write your first own one) for a process your team actually repeats.
- [ ] **Pick your first autonomous task** – one bounded job that passes
      [Lab 07b's contract](07-WORKFLOWS.md#the-contract-what-must-be-true-before-you-leave):
      verifiable goal, feedback signal, guardrails.
- [ ] **Wire one CI check an agent can use** – a test suite, lint gate, or build an unattended run
      can converge on.
- [ ] **Decide your model and budget strategy** – subscription vs. metered, which tier for which
      task type, and a spend cap for anything autonomous.

Keep the [cheat sheet](labs/cheat-sheet.html) where you can see it – it is the whole workshop on
one page.

## Using This in the Workshop

Close the loop in [Lab 08b – Adoption and Outlook](labs/08b-adoption.html): hold your project against the brief
and goal you wrote in [Lab 00](labs/00-getting-started.html), write your adoption plan, and decide
your model and budget strategy before you leave.
