# Orchestrator App

Once an agent works reliably, the human becomes the bottleneck. Running ten agents is easy; knowing
which one needs you is the hard part. The orchestrator app – also called the Agentic Development
Environment – exists for exactly that: it sits above the harnesses and keeps track of the work, not
of the code.

This chapter follows the
[Orchestrator app section of the guide](https://agentic-software.io/agentic#orchestrator-app).

## Table of Contents

- [Threads, not windows](#threads-not-windows)
- [One thread, one worktree](#one-thread-one-worktree)
- [Choosing an app](#choosing-an-app)
- [Without an orchestrator app](#without-an-orchestrator-app)
- [Companion apps](#companion-apps)
- [Using this in the workshop](#using-this-in-the-workshop)

## Threads, Not Windows

An editor is organized around files. Agentic work is organized around tasks: each task is a thread –
a conversation with one agent, in one checkout, towards one result. What you need to see at a glance
is the state of each thread:

| State           | Meaning                                       | Your move                  |
| --------------- | --------------------------------------------- | -------------------------- |
| Running         | The agent works                               | Nothing – look elsewhere   |
| Waiting for you | A question, an approval or a result to review | Answer, approve or review  |
| Snoozed         | Blocked on something outside, e.g. a CI run   | Come back when it wakes up |
| Done            | Reviewed and accepted, or discarded           | Close it                   |

That is the model of a mailbox or a to-do list, and the guide's pick, T3 Code, treats every thread
that way – across every subscription, model and machine you have. A thread that waits for an answer
you did not see costs more than a slow model.

## One Thread, One Worktree

Two agents in one checkout get in each other's way: they overwrite files, run each other's half-done
code and produce one tangled diff. So every thread works in its own Git worktree – a second working
directory on its own branch, backed by the same repository.

[`CODING_STANDARDS.md`](CODING_STANDARDS.md), section "Tooling", holds the rules of this workspace: a
worktree next to the repository instead of a second clone, its own `node_modules`, never a symlink to
the main one. Chapter 7, [Parallelizing with Git worktrees](07-WORKFLOWS.md#parallelizing-with-git-worktrees),
covers how finished work comes back – one result at a time, each through review.

## Choosing an App

The guide's position, as of November 2026: T3 Code, and no other option comes close. What to look for
in any candidate:

- **State per thread**, visible without opening the thread.
- **A worktree per thread**, created and removed by the app.
- **Every harness you use** behind one interface, so the model routing of
  [chapter 1](01-MODEL.md) is one click, not one app per vendor.
- **More than one machine**, when long runs move off your laptop.

## Without an Orchestrator App

Nothing in this workshop requires one. The same practice works by hand: one terminal per thread, one
`git worktree add` per task, and a three-column list of what is running, what waits for you and what
is done. The app automates that routine; it does not replace the discipline behind it. Start by hand
with two threads, and you will know what you want the app to do for you.

## Companion Apps

A few small tools remove friction from the loop around the agents: voice dictation, a Git GUI for
reviewing diffs, a screenshot tool, a clipboard history. The
[README](README.md#recommended-ai-companion-apps) lists the recommendations.

## Using This in the Workshop

Work through [Lab 03 – Orchestrator App](labs/03-orchestrator-app.html): give one thread its own
worktree, run a second thread next to it, track both through their states, and clean up. The bonus
part installs the companion apps.
