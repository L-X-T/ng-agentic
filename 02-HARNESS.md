# Harness

The harness turns the model into an agent: **Agent = Model + Harness**. A coding agent is a language
model in a loop – the model proposes an action, the harness runs the tool and hands back the result,
and the model decides the next step. The harness also decides which tools, permissions and context
the model gets, so it matters almost as much as the model itself.

This chapter follows the [Harness section of the guide](https://agentic-software.io/agentic#harness)
and shows how this repository is wired for more than one harness at a time.

## Table of Contents

- [What controls what](#what-controls-what)
- [Choosing a harness](#choosing-a-harness)
- [One repository, many harnesses](#one-repository-many-harnesses)
- [Tools: MCP servers](#tools-mcp-servers)
- [Permissions and secrets](#permissions-and-secrets)
- [Using this in the workshop](#using-this-in-the-workshop)

## What Controls What

| Part                          | Responsibility                              | Evidence                           |
| ----------------------------- | ------------------------------------------- | ---------------------------------- |
| Model                         | Reasons and proposes actions                | Selected model and version         |
| Harness                       | Loads context and executes permitted tools  | Settings and transcript            |
| Project instructions          | Persistent repository conventions           | Loaded `AGENTS.md` path            |
| Skill                         | Task-specific process, loaded when selected | Selected `SKILL.md` path           |
| Tool or script                | Performs a concrete operation               | Arguments, output, exit status     |
| Verification and human review | Check behavior and accept the result        | Tests, observations, reviewed diff |

Instruction precedence and discovery differ by harness. Inspect the files actually loaded. A written
rule guides behavior; a permission setting controls an operation; neither is proof that the requested
feature works.

## Choosing a Harness

The guide names three favorites, as of November 2026:

- **Claude Code** – the harness that works with the Claude subscription. Subscriptions are the
  general recommendation for agentic coding, which makes this the default for the Claude models.
- **OpenCode** – the recommendation as soon as you pay API prices. In the guide's bench it was the
  cheapest harness, at about half the cost of Claude Code, and it reaches many models through
  OpenRouter.
- **Pi** – the plan B. In the same bench the same model cost about 60% of what it cost in Claude Code.

OpenCode and Pi are open source. The bench figures compare cost only, with one model; the quality of
those runs was not reviewed. The GPT models run in Codex on the ChatGPT subscription, Gemini runs in
Antigravity, and an [orchestrator app](03-ORCHESTRATOR-APP.md) drives all of them from one place.

Pick by what you pay for and what your team already uses. The rest of the workshop does not depend on
the choice: the instructions, the skills and the checks live in the repository, not in the harness.

## One Repository, Many Harnesses

Every harness reads its own file, but the rules must exist only once. This repository solves that
with one entry point and thin pointers:

- [`AGENTS.md`](AGENTS.md) is the entry point every tool reads; Codex reads it natively.
- [`.claude/CLAUDE.md`](.claude/CLAUDE.md) and [`.opencode/OPENCODE.md`](.opencode/OPENCODE.md) with
  [`opencode.json`](opencode.json) hold what belongs to one harness only: model routing and tool
  mechanics.
- `.codex/config.toml` holds Codex's MCP servers.
- `.cursorrules`, `.clinerules`, `.github/copilot-instructions.md`, `.gemini/GEMINI.md`,
  `.junie/AGENTS.md` and `.windsurf/rules/guidelines.md` only point to `AGENTS.md` and
  [`CODING_STANDARDS.md`](CODING_STANDARDS.md).

Project rules go into `CODING_STANDARDS.md`, agent permissions into `AGENTS.md`, model routing into
the matching harness file. [Chapter 5](05-INSTRUCTIONS-AND-SKILLS.md) writes these files; the
[README](README.md#finish-the-ai-setup) records the commit that wired them.

## Tools: MCP Servers

The Model Context Protocol gives the agent real tools. This workspace registers three servers in
`.mcp.json` – Angular CLI, Spartan UI and Chrome DevTools – and mirrors them
into the locations of the tools that do not read the root file: `.vscode/mcp.json`,
`.junie/mcp/mcp.json` and `.codex/config.toml`.

These three are examples that fit this workspace. Every team curates its own set: **each MCP server
costs context and trust**, so register only the servers that earn their place. The Angular CLI server
(`ng mcp`) is the one the workshop requires – safe, schema-validated CLI access plus version-correct
best practices and a documentation search.

## Permissions and Secrets

There is no cross-vendor ignore standard yet, so configure each tool deliberately:

- Claude Code's `permissions.deny` rules guard its built-in file tools but may not cover shell
  commands.
- Codex has no deny rule in this repository – `.codex/config.toml` holds its MCP servers only – so it
  relies on its sandbox and approval mode alone.

Neither mechanism is a complete security boundary. Verify the configured behavior with a harmless
fixture, keep real secrets outside the checkout, use sandboxing for filesystem isolation, and prefer
short-lived, scoped credentials. Before an agent runs unattended, tighten further – chapter 7,
[Hardening the harness](07-WORKFLOWS.md#hardening-the-harness), covers permissions, deny rules, prompt
injection and vetting MCP servers.

## Using This in the Workshop

Work through [Lab 02 – Harness](labs/02-harness.html): find out what your harness loaded, make one
successful Angular MCP call, and test a secret-deny rule with a harmless fixture.
