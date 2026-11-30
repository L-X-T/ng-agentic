# NG Agentic Engineering

![Agentic Engineering workshop overview](AE-workshop-overview.png)

This sketch outlines the Agentic Engineering workshop arc: one model per role, a harness that loads the repository's rules, an orchestrator app that keeps parallel threads apart, a verification layer the agent checks its own work against, and the instructions and skills that tell it what good looks like – then prompting and reviewing, the two bookends of every agentic loop, AI-supported workflows with a human in the loop or fully autonomous, targeted Angular refactoring, and the adoption: what agentic engineering costs, how it scales to teams and monorepos, and where it is heading. The workshop intro slides are available in [AE-intro.pdf](AE-intro.pdf). It connects directly to my recent [Agentic Engineering blog post series](https://www.angulararchitects.io/blog/best-llms-for-angular/), where I walk through the model choices, app and harness tradeoffs, costs, data privacy questions, and final setup recommendations behind the workshop.

A practical Angular workspace starter with modern best practices, AI-ready tooling, and scalable project setup guidance.

This project was generated using [Angular CLI](https://github.com/angular/angular-cli) version 22.0.0 on June 6th, 2026.

## Workshop entry point

Start with [Lab 00](labs/00-getting-started.html), then follow the eight chapters. The first five
build the stack, in the order of the [Guide to Agentic Engineering](https://agentic-software.io/agentic);
the last three put it into practice.

| #   | Chapter                                                    | Labs                                                                           |
| --- | ---------------------------------------------------------- | ------------------------------------------------------------------------------ |
| 1   | [Model](01-MODEL.md)                                       | [01](labs/01-model.html)                                                       |
| 2   | [Harness](02-HARNESS.md)                                   | [02](labs/02-harness.html)                                                     |
| 3   | [Orchestrator app](03-ORCHESTRATOR-APP.md)                 | [03](labs/03-orchestrator-app.html)                                            |
| 4   | [Verification layer](04-VERIFICATION-LAYER.md)             | [04](labs/04-verification-layer.html)                                          |
| 5   | [Instructions and skills](05-INSTRUCTIONS-AND-SKILLS.md)   | [05a](labs/05a-instructions.html), [05b](labs/05b-skills.html)                 |
| 6   | [Prompt and review](06-PROMPT-AND-REVIEW.md)               | [06a](labs/06a-prompting.html), [06b](labs/06b-reviewing.html)                 |
| 7   | [Workflows](07-WORKFLOWS.md)                               | [07a](labs/07a-hitl-workflows.html), [07b](labs/07b-autonomous-workflows.html) |
| 8   | [Refactoring and adoption](08-REFACTORING-AND-ADOPTION.md) | [08a](labs/08a-refactoring.html), [08b](labs/08b-adoption.html)                |

[WORKSHOP.md](WORKSHOP.md) explains the chapter checkpoints and delivery record;
[VERIFICATION.md](VERIFICATION.md) defines the checks used throughout.
The commands below also document how this repository was built, commit by commit: the tooling of
chapter 4, the instructions of chapter 5, and the harness files and MCP servers of chapter 2.

## Generate a new project with the CLI

To start we've created a new Angular project using the `ng new` command:

```shell
ng new ng-agentic
```

This sets up the basic structure of your Angular application, including configuration files, dependencies, and a simple starter component. It also initializes a Git repository for version control.

### Fix initial commit

We fixed the initial commit by removing unnecessary duplications of the `AGENTS.md` instructions and running the following command:

```shell
pnpm format
```

which then executes:

```shell
prettier --write .
```

To avoid doing this manually every time, we can set up a pre-commit hook using Husky to automatically run the formatter before each commit.

## Install & setup Husky

### Install Husky

```shell
pnpm add -D husky
```

### Initialize Husky

```shell
pnpm exec husky init
```

### Update .husky/pre-commit

```shell
pnpm format
```

## Install Angular ESLint

To ensure code quality and consistency, we install Angular ESLint in our project. This tool helps us identify and fix issues in our TypeScript code according to best practices.

Our pre-commit hook only runs the formatter so far, so we add Angular ESLint with the following command:

```shell
ng add angular-eslint
```

Besides the `angular-eslint` package itself this also registers the `angular-eslint` schematic collection in `angular.json` and pins `@angular-eslint/builder` as an explicit devDependency, so the lint builder resolves reliably under pnpm.

### Lint-staged

We configured Angular ESLint to run as part of our development workflow, ensuring that any new code adheres to our coding standards before it's committed to the repository.

```shell
pnpm add -D lint-staged
```

In our `package.json`, we added the following configuration to run ESLint on staged files:

```json
{
  "lint-staged": {
    "*.{html,js,ts}": ["eslint --fix", "prettier --write"],
    "*.{css,json,md,scss}": ["prettier --write"]
  }
}
```

We updated our Husky pre-commit hook to run lint-staged:

```shell
pnpm exec lint-staged
```

This way, we can maintain code quality without having to remember to run the commands manually.

### Extend ESLint configuration

By adding more rules to our flat ESLint configuration in `eslint.config.js`, we can enforce better
coding practices and catch potential issues early. Look at `eslint.config.js` to see my
recommendations.

To apply the new ESLint rules, we can run the following command:

```shell
ng lint --fix
```

There are two remaining issues that we need to fix manually:

```text
/Users/lxt/ng/ng-agentic/src/app/app.ts
  4:1  warning  The component's `changeDetection` value should be set to `ChangeDetectionStrategy.OnPush`  @angular-eslint/prefer-on-push-component-change-detection

/Users/lxt/ng/ng-agentic/src/main.server.ts
  5:47  error  Missing return type on function  @typescript-eslint/explicit-function-return-type
```

Because these are mechanical fixes, we can ask `codex` or another agent to make them for us. The `OnPush` rule was removed from the configuration later: `OnPush` is the default in Angular v22+, and the style guide says not to set it explicitly.

## Angular Coding Style Guide

Find our [Angular Coding Style Guide](style-guide/style-guide.md) in the `style-guide` folder.

It contains general guidelines for writing clean and maintainable code in Angular projects, as well as specific style guides for different file types such as Git commits, HTML templates, NPM packages, SCSS styling files, and TypeScript files.

Anyone who copies and pastes this style guide should replace the `lxt-` class-name prefix with a prefix that is meaningful for her or his own app.

## Opinionated Agent Instructions

This commit replaces the generic Angular guidance file with two files. [`CODING_STANDARDS.md`](CODING_STANDARDS.md) is the working agreement for people and agents alike: the style guide map, tooling, Git and pull requests, the implementation rules of this codebase and the checks every change passes. [`AGENTS.md`](AGENTS.md) shrinks to what only concerns AI agents: what they may do on their own in Git, with pull requests and with dev servers, and how they treat user edits. Personal settings stay out of both, in a git-ignored `AGENTS.local.md`.

Two things to keep in mind when adopting these instructions:

- **They are tuned for a specific model generation.** These instructions were developed and tested against Opus 4.5 to Opus 4.8 and GPT-5.2 to GPT-5.5. Now that the next, more intelligent generation has arrived – Fable 5.2, Opus 5.5, GPT-6.2 Astra, GPT-6.2 Sol, Gemini 4 Neon – that reevaluation is due: check whether the detailed instructions on Angular and TypeScript best practices are still necessary to get high-quality code output, or whether the newer models already internalize them. Treat this as a constantly evolving instruction set, not a finished artifact.
- **Less can be more.** Parts of the community argue that shorter instruction files outperform long ones, because every rule competes for the model's attention. So don't copy this file verbatim – play around with the instructions, measure what actually changes your output quality, and fine-tune them for your own projects and workflows.

## Finish the AI Setup

In the last commit we wrapped up the agentic tooling so every AI tool – Claude Code, Codex, Cursor, Cline, Junie, Gemini, Windsurf, GitHub Copilot and VS Code – works from the same conventions and the same servers:

- **Reduced accidental secret reads per tool** – there's no cross-vendor ignore standard yet, so
  configure each tool deliberately. Claude Code's `permissions.deny` rules guard its built-in file
  tools but may not cover shell commands. Codex has no deny rule in this repository and relies on its
  sandbox and approval mode alone. Neither
  mechanism is a complete security boundary. Verify the configured behavior with a harmless fixture,
  keep real secrets outside the checkout, use sandboxing for filesystem isolation, constrain shell
  access for unattended runs, and prefer short-lived, scoped credentials.
- **Registered MCP servers** in `.mcp.json` (Angular CLI, Spartan UI and Chrome DevTools) and
  mirrored them into the tool-specific locations that don't read the root file:
  `.vscode/mcp.json`, `.junie/mcp/mcp.json` and `.codex/config.toml`. These three servers are examples
  that fit this workspace – every team should curate its own set. Each MCP server costs context and
  trust, so only register servers that earn their place in your project.
- **Added thin per-agent files** (`.cursorrules`, `.clinerules`, `.junie/AGENTS.md`, `.gemini/GEMINI.md`, `.windsurf/rules/guidelines.md`, `.github/copilot-instructions.md`) that defer to `AGENTS.md` and `CODING_STANDARDS.md`, plus `.claude/settings.json` to enable the project MCP servers.
- **Moved the Prettier configuration into `prettier.config.js`** and added an `ng:update` script to `package.json` for upgrading Angular.

## Feedback Loops

Agentic feature work is strongest when every change is checked against fast, concrete feedback from the application.
The core agent-facing expectations behind these loops are also captured in [CODING_STANDARDS.md](CODING_STANDARDS.md) – lint, static verification and test setup boundaries – and in [AGENTS.md](AGENTS.md) – serving ownership and Chrome debugging.

### Linting

Linting turns the project's static rules into immediate feedback for an agent by catching style, accessibility, and TypeScript issues before runtime. Run `ng lint` or the repo's lint script and feed any diagnostics back into the next agent prompt.

### Building

A build verifies that the full Angular graph still compiles and that strict TypeScript, templates, imports, and bundling remain valid. When `ng build` or the project build target fails, the error output gives the agent exact files and symbols to fix.

### Serving

Serving the app creates the live feedback loop for manual checks, browser inspection, and debugging. I prefer to start and stop the dev server myself in a terminal so I keep full control of the running process, and agents should use the already-running app instead of starting it for me.

### Chrome Debugger

Some tools, including Codex, provide an internal browser that agents can use for debugging browser state, console errors, network traffic, and interaction bugs. I still prefer running Chrome in debugging mode for this feedback loop: start Chrome with a remote debugging port – the [Chrome DevTools remote debugging docs](https://developer.chrome.com/docs/devtools/remote-debugging/local-server) explain the setup in more detail – for example `open -na "Google Chrome" --args --remote-debugging-port=9222 --user-data-dir=/tmp/chrome-agent-debug` – then connect Chrome DevTools or an agent browser tool to `http://localhost:9222`.

### E2E Testing

E2E tests exercise real user flows in the browser, so they catch integration and interaction bugs that linting and builds miss. When a Playwright or Cypress run fails, screenshots, traces, logs, and failure messages become focused feedback that an agent can use to repair the feature.

With that in place, the setup is ready to take for a spin – see [Step 3 of Lab 05a (take it for a spin: validate the setup)](labs/05a-instructions.html#s3).

## Recommended AI Companion Apps

Agentic work changes what you do all day: less typing code, more talking to agents, reviewing diffs, and shuttling context between apps. These eight companion apps support exactly that. None of the links below are referral links, just my pure recommendations – the only exception is the Wispr Flow link, and that one is written out so you can see it.

### Optional companion apps

#### Wispr Flow

Wispr Flow is a system-wide voice dictation app – you speak, it types into whatever app has focus. Prompting agents is much faster when you talk instead of type. Stop pretending it's still 2025. ☺ Get a free month via <https://wisprflow.ai/r?ALEXANDER14084> – yes, that's a referral link, but a really good one.

#### Git GUI

A Git GUI makes it easy to review agent-generated changes, stage them selectively, and switch branches – especially if you otherwise live in VS Code. Look at the [Git GUI overview](https://git-scm.com/tools/guis) or use [Fork](https://fork.dev).

#### Ghostty or WezTerm

We preferably drive agents from super apps like Codex, Claude Desktop, Cursor, or even T3 Code – but for the CLI moments that remain, a modern terminal like [Ghostty](https://ghostty.org) (mac) or [WezTerm](https://wezterm.org) (cross-platform) is worth it.

#### Clipboard History Manager

You constantly shuttle prompts, snippets, and screenshots between agents, editors, and browsers. [Raycast](https://raycast.com) (mac) or [Ditto](https://ditto-cp.sourceforge.io) (win) make sure you never lose one to the next copy.

### More optional tools

#### GitHub CLI

Agents lean on the [GitHub CLI](https://cli.github.com) (`gh`) for creating pull requests, reading issues, and checking CI – install it once and every agent can use it.

#### Screenshot Tool

Screenshots are the fastest way to hand visual context – broken layouts, design references, error dialogs – to an agent. Use e.g. [Shottr](https://shottr.cc) (mac) or [ShareX](https://getsharex.com) (win).

#### Markdown WYSIWYG Editor

Agentic workflows produce a lot of Markdown – plans, reviews, docs like this one. [Typora](https://typora.io) (cross-platform) makes editing them pleasant.

#### Window Manager / Split Screen Helper

Agent, editor, and browser side by side is the standard layout – [Rectangle](https://rectangleapp.com) (mac) or [FancyZones](https://learn.microsoft.com/en-us/windows/powertoys/fancyzones) (win, part of PowerToys) get you there with one shortcut.

## Instructions and Skills

Beyond the shared conventions, this workspace ships a library of **agent skills** under
`.agents/skills/` – focused, reusable capabilities an AI agent can invoke for Angular work
(generating a new app, signal forms, data access, SignalStore state, migrations, refactoring,
accessibility, performance and security reviews, prototyping, unit and e2e tests, verifying a
feature in the browser) and for the agentic process itself (skill authoring, brainstorming and grilling, plan
execution, test-driven development, bug diagnosis, code review, prose de-slopping, handover, git
stack rewrites, and the delivery path from a GitHub issue through a review council to a babysat
pull request). Each skill is a folder with a `SKILL.md` plus optional `references/`,
`scripts/`, or `assets/` support files loaded just in time, split into **custom** skills
authored here (MIT-licensed) and **third-party** skills adapted from public sources with their
origins and local adaptations recorded.

See [`05-INSTRUCTIONS-AND-SKILLS.md`](05-INSTRUCTIONS-AND-SKILLS.md#skills) for the full directory – every skill with a one-line description,
grouped into custom and third-party.

## Prompt and Review

### Prompting & Context

Skills give the agent repeatable processes; the prompt decides which process runs and against
what understanding. [`06-PROMPT-AND-REVIEW.md`](06-PROMPT-AND-REVIEW.md#part-1--prompting--context) covers the anatomy of a good prompt –
observation, goal, constraints, scope, check – and the three levels used throughout this
workshop: the **simple prompt**, the **interactive prompt** where the agent asks you clarifying
questions one at a time, and the **intense session** driven by the
[`grill-me`](.agents/skills/grill-me/SKILL.md),
[`grill-with-style`](.agents/skills/grill-with-style/SKILL.md), or
[`brainstorming`](.agents/skills/brainstorming/SKILL.md) skills. It also covers managing the
session itself – treating the context window as a budget, preferring one task per session, and
carrying work across sessions with the [`handover`](.agents/skills/handover/SKILL.md) skill.

Practice up to three levels on your own project in
[Lab 06a – Prompting & Context](labs/06a-prompting.html).

### Reviewing

The prompt opens the loop; review closes it. The agent can prepare the diff and explain the
tradeoffs, but the human owns the final judgment – and, in this workshop's default flow, the
commit. [`06-PROMPT-AND-REVIEW.md`](06-PROMPT-AND-REVIEW.md#part-2--reviewing)
covers the practice: let the feedback loops go first, pick an explicit review scope, run the two
passes (correctness against requirements, then style-guide conformance), dispatch an independent
reviewer with the [`code-review`](.agents/skills/code-review/SKILL.md) skill, and act on findings
by severity – verifying each one before touching the code.

Review a real diff end-to-end in [Lab 06b – Reviewing](labs/06b-reviewing.html).

## Workflows

### Human-in-the-Loop Workflows

Prompting opens the loop and reviewing closes it; workflows decide how much structure belongs
between those bookends before an agent starts editing. The workflow pyramid in
[`07-WORKFLOWS.md`](07-WORKFLOWS.md#part-1--human-in-the-loop-workflows) – illustrated in
[`07-WORKFLOWS.png`](07-WORKFLOWS.png) – is the decision model: every level starts with a
[prompt](06-PROMPT-AND-REVIEW.md#part-1--prompting--context) and optional grilling, then adds the right middle steps for the size of the
work, and ends with [review](06-PROMPT-AND-REVIEW.md#part-2--reviewing) including the user commit or commits. The human stays
in the loop throughout: every spec, plan, phase, and diff passes your review before the agent
continues.

Practice that decision in [Lab 07a – Human-in-the-Loop Workflows](labs/07a-hitl-workflows.html).

### Autonomous Workflows

The opposite mode is working **away from keyboard**:
[`07-WORKFLOWS.md`](07-WORKFLOWS.md#part-2--autonomous-workflows) covers the autonomy ladder – goal-driven runs
that iterate until a verifiable condition holds, recurring loops that babysit CI and PRs,
orchestrators that fan work out to subagents, and always-on agents running 24/7 on a dedicated
machine with systems like OpenClaw or Hermes. Autonomy is earned by verifiability: it needs a
checkable definition of done, feedback signals inside the run, and guardrails – and the review
invariant is only deferred, never waived.

Climb the ladder in [Lab 07b – Autonomous Workflows](labs/07b-autonomous-workflows.html).

## Refactoring and Adoption

### Refactoring Angular

Turning a dusty, legacy component into modern, signal-based Angular has its own playbook in
[`08-REFACTORING-AND-ADOPTION.md`](08-REFACTORING-AND-ADOPTION.md#part-1--refactoring-legacy-angular): a repeatable **7-step blueprint** – Analyse → Declutter →
Update → Modernize → Type → Refactor → Review – wrapped in AI guardrails and a verify-every-step
gauntlet (build → lint → format → test); step 3, Update, runs once per workspace, not per
component. It is driven by the
[`ng-refactor`](.agents/skills/ng-refactor/SKILL.md) skill (which pairs with
[`ng-migrate`](.agents/skills/ng-migrate/SKILL.md) for the official migration schematics), and you
can work it end-to-end on a real component in
[Lab 08a – Refactoring a Dusty Angular Component](labs/08a-refactoring.html).

The fallback table feature in this workspace intentionally carries lint debt for the refactoring
exercise; record that red baseline before changing production code. The intentional debt extends
to the workspace shell: the app deliberately runs zone-based change detection (an explicit,
documented exception in [`CODING_STANDARDS.md`](CODING_STANDARDS.md)) and relaxed build budgets in
`angular.json` to host the legacy table. The legacy table components are explicitly pinned to
`ChangeDetectionStrategy.Eager` – the v22 name for the former default semantics, and what `ng update`
pins on migrated legacy components. The exercise's core target is moving them to `OnPush`; restoring zoneless and
tightening the budgets is the bonus round, since legacy code usually depends on zone-driven
timing and only survives the jump to zoneless after OnPush and the signal migration have landed.

### Adoption and Outlook

The closing part steps back from technique: [`08-REFACTORING-AND-ADOPTION.md`](08-REFACTORING-AND-ADOPTION.md#part-2--adoption-and-outlook) sums up the arc –
one model per role, the harness, the threads and worktrees, the verification layer, the instructions
where the repo is the prompt, the skills, the five-part prompt, the two review passes,
the pyramid, the ladder, and the blueprint, all held together by one invariant – and adds the
economics the other chapters only touched: flat subscriptions vs. token pricing, evaluating model
configurations on your own acceptance cases, and spend caps before you climb the autonomy ladder,
with value measured in accepted outcomes – reviewed changes, correct diagnoses, justified rejections –
rather than tokens burned. From there it looks outward: bringing the setup
to your team as shared, PR-reviewed contracts, scaling it to Nx monorepos, what improving model
generations mean for your instruction files, and a first-week todo list.

Close the loop on your own project in [Lab 08b – Adoption and Outlook](labs/08b-adoption.html).

## Hands-on Labs

The workshop labs are designed to be applied to your own Angular workspace, not just this
repository. [Lab 00](labs/00-getting-started.html) is pre-work – finish it before the workshop
day so the sessions start with a working toolchain:

- [Lab 00 – Getting Started](labs/00-getting-started.html): install this workspace, verify the
  toolchain, and choose the project you will carry through the workshop.
- [Lab 01 – Model](labs/01-model.html): assign a model to each role, record your configuration, and
  compare two configurations on one task.
- [Lab 02 – Harness](labs/02-harness.html): find out what your harness loaded, make one Angular MCP
  call, and test a secret-deny rule with a harmless fixture.
- [Lab 03 – Orchestrator App](labs/03-orchestrator-app.html): give a thread its own worktree, run two
  threads side by side, and track which one needs you.
- [Lab 04 – Verification Layer](labs/04-verification-layer.html): add Prettier, ESLint and the
  pre-commit hook to your own project, then map your eight verification layers.
- [Lab 05a – Agent Instructions](labs/05a-instructions.html): write the style guide,
  `CODING_STANDARDS.md` and `AGENTS.md` for your project, and validate that an agent follows them.
- [Lab 05b – Agent Skills](labs/05b-skills.html): use one or two skills on your own project, then
  create a custom skill for a repeatable process.
- [Lab 06a – Prompting & Context](labs/06a-prompting.html): run the same task as a simple prompt,
  an interactive prompt, and a grilling session, and learn when each level pays off.
- [Lab 06b – Reviewing](labs/06b-reviewing.html): gate a real diff through the feedback loops, run
  an independent agent review, and act on the findings by severity.
- [Lab 07a – Human-in-the-Loop Workflows](labs/07a-hitl-workflows.html): choose the right workflow
  for tasks, features, and app-sized work – and gate every step of it.
- [Lab 07b – Autonomous Workflows](labs/07b-autonomous-workflows.html): run a goal-driven session, then a
  recurring loop or an orchestrated fan-out unattended, and review the accumulated diff.
- [Lab 08a – Refactoring a Dusty Angular Component](labs/08a-refactoring.html): run the 30-minute
  booking-summary exercise in this workspace, then use the `ng-refactor` skill on your own legacy
  codebase; the workspace's `src/app/components/table/` feature is the advanced continuation.
- [Lab 08b – Adoption and Outlook](labs/08b-adoption.html): close the workshop – hold your project against the
  Lab 00 goal, write your adoption plan, and decide your model and budget strategy.

Keep the [workshop cheat sheet](labs/cheat-sheet.html) at hand – one printable page with the
five prompt parts, the two review passes, the workflow pyramid, the autonomy ladder, the
7-step refactoring blueprint, and the first-week checklist.

## Keeping the Material Fresh

The agentic ecosystem moves faster than any workshop schedule, so give the material a freshness
pass before each delivery: re-check the external tools and links the chapters cite (OpenClaw,
Hermes Agent, SkillSpector, the companion apps), re-run the capability check behind `/goal` and
`/loop` on the installed agents, and re-run [Lab 05a's validation loop](labs/05a-instructions.html#s3) on the newest
model generation – [`08-REFACTORING-AND-ADOPTION.md`](08-REFACTORING-AND-ADOPTION.md#where-this-is-heading) explains how to evaluate instruction changes across models. The link and capability checks are bounded
enough for a [recurring loop](07-WORKFLOWS.md#recurring-loops) to report on; judging what a
newer model still needs stays a human pass.
