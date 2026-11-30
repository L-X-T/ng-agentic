# Delivering and evaluating the workshop

## Start here

Use Lab 00 before class and Labs 01 to 05a for the stack: model, harness, orchestrator app,
verification layer and instructions. The required path uses one coding agent,
Angular MCP, project instructions, lint/format checks, and a unit-test baseline. Other harnesses,
Spartan, browser automation, and companion apps are extensions when a task needs them.

By the end, participants should be able to name the instructions an agent loaded, inspect a useful
tool call, verify a change against observable behavior, and justify whether agent assistance helped.
Keep a short mandatory goal before starting: "By the end I can demonstrate [what] by [evidence]." Stretch goals
are optional. A participant may conclude that a task is better done without an agent.

## Chapter checkpoints

The branch history is the curriculum: `model`, `harness`, `orchestrator-app`, `verification`,
`instructions-skills`, `prompt-review`, `workflows` and `refactoring-adoption`. Each chapter branch includes its predecessors. Later code,
packages, and examples must not become prerequisites of an earlier chapter. `main` below them
has individual commits for formatting, hooks, ESLint, style guides, and agent instructions.

The `model` branch is the first checkpoint above `main`; it adds the labs. Run the [verification contract](VERIFICATION.md)
at this checkpoint. Use the facilitator's saved revision when following along; don't change branches
with uncommitted work. Use a separate worktree when comparing versions.

## Delivery record

Fill this in before each delivery. Unknown or untested entries stay explicit.

| Field                      | Record                                                             |
| -------------------------- | ------------------------------------------------------------------ |
| Material owner             | Facilitator's name                                                 |
| Delivery date and revision | Date; branch; `git rev-parse HEAD`                                 |
| Tested environment         | OS; Node; exact pnpm from package.json                             |
| Agent                      | Product, CLI/app/IDE, version, model, effort, sign-in checked      |
| Tool access                | Loaded instruction file; successful Angular MCP call               |
| Static baseline            | Results from VERIFICATION.md, diagnostics and exceptions           |
| Browser baseline           | URL, app revision, smoke observation; automated specs if installed |
| External guidance          | Official source, date checked, changed capability                  |
| Outstanding issues         | Owner, workaround, and whether class can proceed                   |

Do not label an entire environment "tested" because one command worked. Keep the actual report
alongside this record. Installing dependencies must preserve the lockfile.

## Two-day schedule

Lab 00 is pre-work (about 30 minutes). The workshop runs over two days with four chapters a day: two
before lunch and two after. This schedule assumes 09:00–16:30 days; align the intro deck's timetable
slide with it before delivery. Every taught block includes a short demonstration and a debrief; the
definition of done of its labs is the required live outcome. Adjust after observing a delivery, not by
quietly moving required work into homework.

### Day 1

| Time        | Block                  | Required live evidence                                                                      | Extension                                    |
| ----------- | ---------------------- | ------------------------------------------------------------------------------------------- | -------------------------------------------- |
| 09:00–09:20 | Introduction and goals | Saved, observable personal goal                                                             | Stretch goal                                 |
| 09:20–10:30 | 1 Model                | Role table; recorded model and effort; two-configuration comparison; routing written down   | The comparison on a task of your own project |
| 10:30–10:50 | Break                  |                                                                                             |                                              |
| 10:50–12:20 | 2 Harness              | Instruction path; MCP call; permission fixture test                                         | Additional harnesses and MCP servers         |
| 12:20–13:10 | Lunch                  |                                                                                             |                                              |
| 13:10–14:20 | 3 Orchestrator app     | One thread in its own worktree; second thread tracked by state; worktree removed            | Companion apps                               |
| 14:20–14:40 | Break                  |                                                                                             |                                              |
| 14:40–16:15 | 4 Verification layer   | Tooling steps on your own project; contract result; eight-layer table with a stopped defect | Stretch goals of the lab                     |
| 16:15–16:30 | Day 1 debrief          | Checkpoint reached and blocking step                                                        |                                              |

### Day 2

| Time        | Block                      | Required live evidence                                                                                            | Extension                                                                       |
| ----------- | -------------------------- | ----------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------- |
| 09:00–09:10 | Recap of day 1             | Open blockers from the day 1 debrief                                                                              |                                                                                 |
| 09:10–10:30 | 5 Instructions and skills  | Style guide and instruction files; verified counter; one skill run; authored match/boundary cases                 | Five-case evaluation and portability                                            |
| 10:30–10:50 | Break                      |                                                                                                                   |                                                                                 |
| 10:50–12:20 | 6 Prompt and review        | Fixed acceptance sheet and comparison observations; scoped findings and evidence-based dispositions               | Handover run; own-project repair/commit                                         |
| 12:20–13:10 | Lunch                      |                                                                                                                   |                                                                                 |
| 13:10–14:30 | 7 Workflows                | Tiny reviewed change; trace worked feature artifacts; goal-driven run; Case 2 blocker report on the prepared path | Implement feature; integration exercise; boundary probe; scheduling/parallelism |
| 14:30–14:50 | Break                      |                                                                                                                   |                                                                                 |
| 14:50–16:00 | 8 Refactoring and adoption | One small characterized state refactor and review; adoption owners, comparison design and limits                  | Full legacy table / workspace update; repeated configuration runs               |
| 16:00–16:30 | Questions and feedback     | Evidence and unresolved blockers                                                                                  | Team follow-up                                                                  |

The labs of chapters 1 to 3 are short (15 to 25 minutes each): the rest of those blocks belongs to the
demonstration and to the participants' own tools and projects. Chapters 4 and 5 are where participants
change their own project, so they get the longest blocks.

## Release and feedback checklist

- Record the material owner, delivery revision and actual tested tool versions.
- Verify chapter ancestry and run each checkpoint with its own lockfile. Never copy later dependencies
  backward to make an early chapter pass.
- Run `pnpm workshop:material` and the [verification contract](VERIFICATION.md). Verify the intentionally
  red autonomy fixture separately; it is excluded from the app suite.
- Read each live definition of done against the schedule. Keep advanced requirements in the extension.
- Check official capability links and record the date. Inspect changed PDF/lab pages visually.
- Keep verification commands in VERIFICATION.md and its runner; link other chapters to that contract.
  Update chapter-specific behavior cases where the behavior is taught.
- Collect time to first useful result, checkpoint reached, blocking step, and one rejected agent claim.
  At the next delivery, change the exercise or guidance that the evidence identifies.
- After one week, ask which convention, skill or feedback loop was adopted and what evidence supports it.

The completed [adoption sheet](labs/cases/adoption.md) is the participant's take-home record.

## Last static verification

On 2026-11-30, `pnpm workshop:check` ran on the `demo` checkpoint on macOS with Node 22.23.5 and
pnpm 10.29.3: the build, the Prettier check and all ten unit tests passed; lint failed with 84 errors
and 109 warnings, all in the legacy table of chapter 8 and its demo page – the intended baseline of
the refactoring exercise. The local material check passed on every checkpoint.
This records static execution only; agent account access, MCP discovery and browser interaction
remain participant preflight checks. Re-run on the revision supplied for the next delivery.

## Facilitation

Allow time for a demonstration, practice, and a short evidence-based debrief. For chapters 1 to 5,
spend the time where participants change their own project: the verification layer and the
instructions. Existing projects can skip steps already proven. Additional tools are homework.

For each exercise, ask: what did you observe, what changed, what proves it, and what remains uncertain?
Record the checkpoint reached and the blocking step. Compare delivery records after class and adjust
the time budget or exercise rather than silently expanding the required work.

Companion apps are personal preferences. Participants can complete the workshop with their existing
terminal/editor, a browser, Git, and one supported coding agent.
