# Prompt and Review

Every piece of agentic work starts with a prompt and ends with a review. These are the two bookends
of the loop: the prompt is the work order the agent runs against, and the review is where a human
accepts or rejects the result. Everything else in this workshop – skills, workflows, autonomy,
refactoring – happens between them.

Part 1 covers the prompt and the context it runs in, Part 2 the review that closes the loop.

## Table of Contents

- [Part 1 – Prompting & Context](#part-1--prompting--context)
  - [The anatomy of a good prompt](#the-anatomy-of-a-good-prompt)
  - [Make the check behavioral](#make-the-check-behavioral)
  - [Context is part of the prompt](#context-is-part-of-the-prompt)
  - [Level 1 – The simple prompt](#level-1--the-simple-prompt)
  - [Level 2 – The interactive prompt](#level-2--the-interactive-prompt)
  - [Level 3 – The intense session](#level-3--the-intense-session)
  - [Choosing the level](#choosing-the-level)
  - [Managing context and sessions](#managing-context-and-sessions)
  - [Anti-patterns](#anti-patterns)
- [Part 2 – Reviewing](#part-2--reviewing)
  - [The review invariant](#the-review-invariant)
  - [Let the machines go first](#let-the-machines-go-first)
  - [Pick an explicit scope](#pick-an-explicit-scope)
  - [Practice with a known result](#practice-with-a-known-result)
  - [The two passes](#the-two-passes)
  - [Reviewing with an agent](#reviewing-with-an-agent)
  - [Acting on findings](#acting-on-findings)
  - [Review early, review often](#review-early-review-often)
- [Using this in the workshop](#using-this-in-the-workshop)

## Part 1 – Prompting & Context

Every piece of agentic work starts with a prompt, and the prompt is one of the factors you can improve alongside the harness, tools, verification and model. A prompt is not a wish – it is a
work order: it tells the agent what you observed, what you want, what must not change, and how
both of you will know the work is done.

This part covers the three levels of prompting used throughout this workshop – the **simple
prompt**, the **interactive prompt**, and the **intense session** (grilling or brainstorming) –
when each one pays off, and how to manage the context and sessions the prompts run in.

### The Anatomy of a Good Prompt

A good prompt starts with an **observation**, a **goal**, and **constraints**, then states
**scope** (which file, which context, desired output) and the **check** (ESLint-clean, tests
pass). This is the _prompting order_, and the
[refactoring blueprint](.agents/skills/ng-refactor/references/blueprint.md) uses it too:

1. **Observation** – what you see: the bug, the smell, the missing behavior. Ground the agent in
   the same reality you are looking at.
2. **Goal** – the outcome, not the method. "Users can filter the table by status" beats "add an
   if statement to the filter function".
3. **Constraints** – what must not change: public APIs, behavior, style-guide rules, files that
   are out of bounds.
4. **Scope** – where to work: the files, the component, the feature folder. Name paths; do not
   make the agent guess.
5. **Check** – the definition of done the agent can verify itself: a green build, a passing
   test, a clean lint run.

The five parts expose assumptions before implementation. They do not guarantee correctness; verify the behavior and inspect the diff.

### Make the Check Behavioral

Use the [booking-filter acceptance sheet](labs/cases/booking-filter.md) for all three levels –
mapped onto a sortable list in your own project, or as the template for a sheet for a task of your
own. It supplies fixed inputs, six observable cases and a comparison table. Build and lint establish
static validity; existing tests protect only the behavior they cover. A new feature also needs
evidence that it exists and works.

Try reviewing a no-op patch against the request. It may pass every existing check while failing
the first new acceptance case. Pair automated feedback with requirement-specific tests or explicit
manual observations. Use [VERIFICATION.md](VERIFICATION.md) for the shared static protocol.

### Context Is Part of the Prompt

The words you type are only half the prompt; the other half is what the agent can see. Keep that
half deliberate:

- **Point at files instead of describing them.** A path costs a few tokens and is always
  accurate; a from-memory description costs a paragraph and is often stale.
- **A screenshot can be the observation.** For visual bugs, a pasted screenshot of the broken
  layout beats three sentences describing it – the screenshot tools from Lab 03's bonus step pay
  off here.
- **Lean on skills for process.** When a task matches a skill from [`05-INSTRUCTIONS-AND-SKILLS.md`](05-INSTRUCTIONS-AND-SKILLS.md#skills),
  describe the task in the skill's own words and let the skill carry the process – the prompt
  stays short and the process stays repeatable.
- **Keep the window lean.** A bloated context dilutes attention and buries your instructions.
  Prefer a narrow, task-specific prompt over pasting everything that might be relevant.

### Level 1 – The Simple Prompt

For small, local, low-ambiguity work, write the five parts in a few sentences and let the agent
run:

```text
The booking table shows cancelled bookings mixed in with active ones (observation).
Add a status filter above the table so users can hide cancelled bookings (goal).
Don't change the BookingService API or the table's sorting behavior (constraints).
Work in src/app/bookings/ only (scope).
Done when Active hides cancelled bookings, All restores them, sorting still works,
and keyboard and empty-state checks pass, alongside the static baseline (check).
```

That is the whole technique. If you can state all five parts without hesitating, the work is
probably small enough that this level is the right one – added ceremony would only slow you
down.

### Level 2 – The Interactive Prompt

When you cannot state the constraints or the scope confidently, don't guess – make the agent
interview you. Run the prompt in two beats: **(1) plan and ask clarifying questions, then
(2) implement.** Never let an agent jump straight to a rewrite.

```text
I want to add a status filter to the booking table.
Before you write any code: propose a short plan and ask me clarifying
questions, one at a time, until the scope is unambiguous.
Then implement the plan we agreed on.
```

Two details do the heavy lifting:

- **"One at a time."** A block of eight questions gets skimmed and half-answered. One question
  gets a real answer, and each answer sharpens the next question.
- **"Before you write any code."** The stop condition keeps the agent from implementing its own
  first guess while you are still typing answer two.

Answering questions feels slower than watching code appear. It is almost always faster than
reviewing code built on the wrong assumption.

### Level 3 – The Intense Session

For ambiguous or high-impact work – a new feature with real design choices, a refactoring with
many valid end states, anything where a wrong assumption is expensive – escalate from questions
to a structured session driven by a skill:

- [`grill-me`](.agents/skills/grill-me/SKILL.md) (third-party, by Matt Pocock) interrogates your
  plan relentlessly, one question at a time, walking every branch of the decision tree until you
  and the agent share the same understanding.
- [`grill-with-style`](.agents/skills/grill-with-style/SKILL.md) (custom) does the same but
  grounds every question in this project's domain language and
  [style guide](style-guide/style-guide.md) – it challenges your plan against the rules you have
  already committed to, and sharpens fuzzy terminology as you go.
- [`brainstorming`](.agents/skills/brainstorming/SKILL.md) (third-party) flips the direction:
  instead of stress-testing a plan you already have, it explores intent and requirements first
  and refuses to let any implementation start before you approve a design.

Rule of thumb: bring a **plan** to a grilling; bring an **idea** to a brainstorming. Either way
the deliverable of the session is shared understanding written down – decisions, constraints,
and terminology the implementation prompt can then reference in one line.

### Choosing the Level

| Situation                                              | Level                                     |
| ------------------------------------------------------ | ----------------------------------------- |
| Small fix, you can state all five prompt parts         | Simple prompt                             |
| You are unsure about constraints, scope, or edge cases | Interactive prompt – agent asks you       |
| Real design choices, expensive if wrong                | Grilling (`grill-me`, `grill-with-style`) |
| Only an idea so far, no plan yet                       | Brainstorming                             |

The levels stack: a grilling session ends with an agreed plan, and that plan becomes the
observation/goal/constraints of a simple implementation prompt. Escalate when ambiguity is high,
de-escalate when it is resolved.

### Managing Context and Sessions

The levels decide how a session starts; just as important is how long you let one run. The
context window is a budget: everything in the session – your instructions, every file the agent
read, every tool transcript, every dead end – competes for the model's attention. A lean session
outperforms a stuffed one, for the same reason a narrow skill beats a bloated `AGENTS.md`: this
is the session-level version of the context-hygiene argument from
[`05-INSTRUCTIONS-AND-SKILLS.md`](05-INSTRUCTIONS-AND-SKILLS.md#why-skills-keep-your-context-clean).

A degraded session announces itself. The agent forgets constraints you agreed on earlier, or
contradicts decisions it made itself twenty messages ago. It repeats broad searches without using
what it learned. Diffs get sloppier, answers get vaguer – the crispness of the session's first hour is gone.

When you see those symptoms, the fix is rarely to push harder – more instructions into an
overdrawn budget just dilute attention further. Instead:

- **One task per session.** When the task is done, start fresh. Carry the decisions worth keeping
  forward in writing, not in the session's memory.
- **Compact mid-task when you must.** Most harnesses can summarize the conversation and continue
  (e.g. `/compact` in Claude Code). Useful when you cannot afford to stop – but a summary loses
  nuance, and a constraint you stated once in passing is exactly the detail it drops. Treat
  compaction as a lossy checkpoint, not a free lunch.
- **Hand over between sessions.** For work that spans sessions, end each one by writing a
  handover document and start the next session from it. This repo ships the
  [`handover`](.agents/skills/handover/SKILL.md) skill for exactly this: it compacts the
  conversation into a document that points the next agent at the decisions, artifacts, and
  skills that matter. The handover doc is the session-level equivalent of the written shared
  understanding a grilling produces.

This is why the five parts matter beyond the first message: a fresh session only works because
the five-part prompt – plus the handover or decision doc it references – carries forward
everything that matters. The session's memory is disposable; the written record is not.

### Anti-Patterns

- **The vague verb.** "Improve", "clean up", "make it nicer" – no observation, no check. The
  agent will pick its own definition of nicer, and it will not be yours.
- **The mega-prompt.** Ten requirements in one message get partially satisfied. Split the work,
  or escalate to a session and let the plan hold the ten requirements instead.
- **Missing constraints.** Invariants you leave unstated – the public API, existing behavior, files
  that are off limits – get decided by the agent. Name them; do not rely on it to find every
  caller of the code it changes.
- **No check.** Without a verifiable "done", the agent stops when the output _looks_ complete.
  Tie "done" to the requested behavior as well as lint and relevant tests.
- **Answering questions nobody asked.** Dumping context the task doesn't need buries the parts
  it does need. Lean beats complete.

## Part 2 – Reviewing

Every piece of agentic work ends with review. The agent can prepare the diff, explain the
tradeoffs, and even review its own output – but the human owns the final judgment. Review is
where agentic speed either becomes shipped quality or becomes shipped regressions; it is the
one step you never delegate away.

This part covers how to review agent work in practice: letting the feedback loops go first,
picking an explicit scope, running the two review passes, using the
[`code-review`](.agents/skills/code-review/SKILL.md) skill for an independent second opinion,
and acting on findings without rubber-stamping them.

### The Review Invariant

Treat every agent diff as a draft from a fast, talented, occasionally overconfident colleague –
never as already-approved work. Three rules follow:

- **The human in the loop commits – my default.** I personally like to stage and commit myself
  as the human in the loop; others validly let their agents work more autonomously – how much
  autonomy to grant is the topic of the workflow chapter right after this one
  ([`07-WORKFLOWS.md`](07-WORKFLOWS.md): human in the loop first, then autonomous).
- **Review at each boundary.** For phased work, review and commit at each phase boundary, not
  one large commit at the end. Ten small reviewed diffs beat one thousand-line archaeology dig.
- **No diff is too simple.** The five-minute change that "obviously works" is exactly the one
  that ships with the silent API break.

### Let the Machines Go First

Your attention is the scarcest resource in the loop, so never spend it on problems a machine
finds for free. Before any human or agent review, run the feedback loops from this workspace's
setup:

```bash
pnpm workshop:check
```

The [verification contract](VERIFICATION.md) defines independent, non-mutating checks and the report.
Repair source during implementation, then verify the final state. A known-red exercise baseline must
be recorded and compared by diagnostics; it does not suppress other checks. Add requirement-specific
behavior tests or observations. When those checks are accounted for, review intent, correctness and design.

### Pick an Explicit Scope

"Review this" invites the agent to guess what "this" is. The
[`code-review`](.agents/skills/code-review/SKILL.md) skill defines four scopes – choose exactly
one before gathering context:

| Scope             | Use when                                       | Inspect with                     |
| ----------------- | ---------------------------------------------- | -------------------------------- |
| Current work      | Reviewing unstaged changes and untracked files | `git status --short`, `git diff` |
| Staged work       | Reviewing only what is ready to commit         | `git diff --cached`              |
| Last commit       | Reviewing exactly the previous commit          | `git show HEAD`                  |
| Merge or PR range | Reviewing branch work against a base           | `git diff <merge-base>..HEAD`    |

Making the scope explicit is what turns "looks fine" into a review with a defined subject – you
know precisely which lines were judged and which were not.

For a PR, compute `git merge-base HEAD <target>` first and use the resulting SHA as the base.
Read untracked files explicitly; `git diff` does not include them. Record the base/head and whether
working-tree changes are included. Re-read the final diff after any repair.

### Practice with a Known Result

Use the [prepared review case](labs/cases/review/requirements.md) when you do not have a useful diff.
Read its requirements and compare the before/after files without consulting the facilitator key.
Write your concerns before running the independent reviewer. Then classify each finding as confirmed,
rejected with evidence, or uncertain. Count confirmed defects, misses and false positives.

A severity label must follow impact. Reproducing a bug confirms its existence; it does not
automatically make the bug Critical.

### The Two Passes

Every review has two passes, in this order:

1. **Correctness against the requirements.** Does the change do what was asked – the goal from
   the prompt, the decisions from the grilling session, the spec if there is one? Look for
   missing edge cases, silent behavior changes, and work the agent did that nobody asked for.
2. **Style-guide conformance.** For each touched file type, check the matching guide from
   [`style-guide/style-guide.md`](style-guide/style-guide.md) – TypeScript, templates, SCSS,
   accessibility, tests, npm, Markdown, or git. Conventions reviewed once per diff stay
   conventions; conventions reviewed never become archaeology.

The order matters: a beautifully conventional change that solves the wrong problem is still
wrong, so correctness earns the first pass.

### Reviewing with an Agent

A second pair of eyes is valuable precisely because it did not write the code – so give the
reviewing agent **independence**. The [`code-review`](.agents/skills/code-review/SKILL.md) skill
dispatches a read-only reviewer subagent with a fresh context: it receives the description,
requirements, verification state, review scope, and diff commands, and returns findings ranked
Critical / Important / Minor. If your agent cannot dispatch subagents, the skill runs the same
read-only review template in-session and says so – you lose some independence, not the review. An agent reviewing its own work in the same session is grading its
own homework; a fresh context breaks the shared assumptions.

For deeper, more specialized passes, this workspace also ships:

- [`ng-review-architecture`](.agents/skills/ng-review-architecture/SKILL.md) – reviews the
  architecture against DDD boundaries and module depth.
- [`ng-review-style-guide`](.agents/skills/ng-review-style-guide/SKILL.md) – audits the whole
  codebase against the project style guides, auto-selected by touched file type, severity-ranked.

Agent reviewers change the economics of reviewing – a thorough pass costs minutes, so it can run
after every task instead of once per release. What they do not change is ownership: their
findings are input to _your_ judgment, not a verdict.

### Acting on Findings

Reviewer findings – human or agent – are claims, not facts. Agents in particular produce
confident false positives, so:

- **Verify every finding against the codebase before editing.** Open the file, read the line,
  reproduce the problem. Never fix what you have not confirmed.
- **Rank and act by severity.** Fix valid **Critical** issues immediately, fix valid
  **Important** issues before proceeding, note **Minor** issues for later instead of letting
  them stall the work.
- **Push back with evidence.** Rejecting a finding requires file/line evidence or test output –
  "it seems fine" is not a rebuttal, in either direction.
- **Close the loop.** After fixing, re-run the feedback loops and re-review the changed portion.
  A fix applied under review pressure is a fresh, unreviewed change.

### Review Early, Review Often

Review is cheapest at the moment a change is small and its intent is fresh:

- **After each task** in agent-driven development – catch issues before they compound into the
  next task's foundation.
- **Before every merge or PR** – the last gate where a problem is still private.
- **When stuck** – a review of the work so far often finds the wrong assumption faster than more
  implementation does.

If a diff has grown too large to review with attention, that is not a reviewing problem – it is
a workflow problem. Split the work into phases and review at each boundary.

## Using This in the Workshop

Work through [Lab 06a – Prompting & Context](labs/06a-prompting.html) after the labs of
chapters 1 to 5. Use the project you chose in [Lab 00](labs/00-getting-started.html) for the exercises:
map the booking filter onto one of its lists, or bring a task it needs and write the acceptance
sheet for it first – prompting technique sticks best when the answers are ones you actually care
about.

Work through [Lab 06b – Reviewing](labs/06b-reviewing.html) after the prompting lab. Bring real
work in progress from your own project if you have it – reviews of work you care about teach
more than reviews of exercises.
