# Awesome Coding Agent Orchestration

A curated list of tools for running coding agents together. It covers agents that call and review each other, terminal orchestrators, git worktree managers for parallel sessions, sandboxes and resource queues, and task boards that agents share.

Every entry is a working tool or protocol with a public repository. I maintain [yoyo](https://github.com/sushilk1991/yoyo) and [baton](https://github.com/sushilk1991/baton), and I mark them as `(maintainer's project)`.

To suggest a tool, read [CONTRIBUTING.md](CONTRIBUTING.md).

Recently added: [weekly picks for 1 January 2027](weekly/2027-01-01.md).

## Contents

- [Agent-to-agent delegation and cross-model review](#agent-to-agent-delegation-and-cross-model-review)
- [Multi-agent CLI and terminal orchestrators](#multi-agent-cli-and-terminal-orchestrators)
- [Git worktree and parallel session managers](#git-worktree-and-parallel-session-managers)
- [Sandboxes, resource queues and execution guards](#sandboxes-resource-queues-and-execution-guards)
- [Protocols, MCP bridges and task boards](#protocols-mcp-bridges-and-task-boards)
- [Compatibility matrix](#compatibility-matrix)
- [How I wire these together](#how-i-wire-these-together)

## Agent-to-agent delegation and cross-model review

- [Codex plugin for Claude Code](https://github.com/openai/codex-plugin-cc): an official OpenAI plugin that lets Claude Code send code reviews and delegated tasks to Codex.
- [Gemini MCP Tool](https://github.com/jamubc/gemini-mcp-tool): an MCP server that lets an AI assistant call Google's Antigravity CLI (`agy`) for large-file and codebase analysis. It can still use Gemini CLI where that CLI is available.
- [Hatcher Relay](https://github.com/HatcherLabs/hatcher-relay): moves selected messages from one coding agent session into a new session in another agent, such as Claude Code, Codex, Cursor, Gemini CLI, or OpenCode. You review and edit the handoff before the new session starts.
- [Orkas](https://github.com/Orkas-AI/Orkas): a desktop app that delegates coding and review to installed agents such as Claude Code and Codex. `(author's project)`
- [PAL MCP](https://github.com/BeehiveInnovations/pal-mcp-server): an MCP server, formerly Zen MCP, that lets a coding CLI call other model providers and spawn other agent CLIs as subagents.
- [pi-swarm](https://github.com/huggingface/pi-swarm): a Pi extension that splits a coding task across a coordinator, workers, and a verifier. The members hand off work on a local board, and each worker gets its own git worktree.
- [Roast](https://github.com/bluesky-social/roast): a cross-model code reviewer. One model proposes defects in a git diff, and a second model confirms or refutes each claim.
- [yoyo](https://github.com/sushilk1991/yoyo): a CLI that lets coding agents such as Claude Code, Codex, and Pi call, review, and cross-check each other. It is one Python file with no dependencies. `(maintainer's project)`

## Multi-agent CLI and terminal orchestrators

- [Agent of Empires](https://github.com/agent-of-empires/agent-of-empires): runs several coding agent CLIs on your machine, each in a persistent session, and lets you steer them from a terminal UI or a browser.
- [amux](https://github.com/mixpeek/amux): runs Claude Code, Codex, and Gemini CLI agents in parallel with a shared task board, schedules, and usage-limit recovery.
- [CLI Agent Orchestrator](https://github.com/awslabs/cli-agent-orchestrator): an AWS Labs tool that lets a supervisor agent delegate work to specialist coding CLIs running in isolated tmux sessions.
- [Claude Squad](https://github.com/smtg-ai/claude-squad): a terminal app that manages several coding agents, such as Claude Code and Codex, and gives each task its own git workspace.
- [Gas Town](https://github.com/gastownhall/gastown): a workspace manager for many coding agents that keeps work state in git-backed storage, with mailboxes and handoffs between agents.
- [herdr](https://github.com/herdrdev/herdr): a terminal runtime that keeps agent sessions running after you detach. It marks each pane as working, blocked, or idle, and it lets agents spawn panes and prompt each other.
- [Lair](https://github.com/elitekid/lair): a desktop app that runs installed coding agent CLIs, such as Codex and Claude Code, and keeps their conversations side by side in one window. It has split panes, git worktrees, and approvals.
- [NTM](https://github.com/Dicklesworthstone/ntm): a Go control plane that starts and coordinates Claude, Codex, and other agents across tmux panes, with work triage and approvals.
- [Spool](https://github.com/ashlrai/spool): a local software factory with a desktop app and a CLI. It gives coding agents a shared job queue, picks a worker for each job, checks the fix, and returns a git patch for review.

## Git worktree and parallel session managers

- [CCManager](https://github.com/kbwo/ccmanager): a CLI that manages coding agent sessions across git worktrees and projects, and restores those sessions after a restart.
- [cmux](https://github.com/craigsc/cmux): a command that runs several Claude Code agents on the same repo, each in its own git worktree.
- [Emdash Classic](https://github.com/generalaction/emdash): a desktop app that runs coding agents in parallel, each in its own git worktree, on your machine or over SSH.
- [Nimbalyst](https://github.com/nimbalyst/nimbalyst): a desktop workspace, formerly Crystal, that runs several coding agents in parallel worktrees and lets you review their diffs.
- [Paradev](https://github.com/ParadevAI/Paradev): a desktop workspace that gives each coding agent task its own worktree, branch, and terminal.
- [workmux](https://github.com/raine/workmux): pairs git worktrees with tmux windows so that each parallel agent gets an isolated checkout.
- [Worktrunk](https://github.com/max-sixty/worktrunk): a CLI for git worktrees, built for running several AI agents on parallel changes.
- [wtp](https://github.com/satococoa/wtp): a git worktree CLI that creates worktrees with automatic paths, runs setup hooks, and removes the branch with the worktree.

## Sandboxes, resource queues and execution guards

- [Agent Kit](https://github.com/digitalhustleexe-source/digital-hustle-agent-kit): checks the Git paths a coding agent changed against the files a task allows, and flags paths outside that scope before you stage the patch.
- [baton](https://github.com/sushilk1991/baton): queues heavy jobs, such as browser renders, video encodes, and local ML, from every agent and terminal on one machine. `(maintainer's project)`
- [BoxLite](https://github.com/boxlite-ai/boxlite): runs OCI images in micro-VMs that an agent can embed as a library, with no daemon.
- [Destructive Command Guard](https://github.com/Dicklesworthstone/destructive_command_guard): a hook that blocks destructive shell, git, and filesystem commands before a coding agent runs them.
- [Microsandbox](https://github.com/superradcompany/microsandbox): runs untrusted workloads, such as agent tasks, in local micro-VMs from standard container images.
- [Sandbox Runtime](https://github.com/anthropics/sandbox-runtime): Anthropic's `srt` tool, which limits filesystem and network access for a process through OS sandboxing, without a container.

## Protocols, MCP bridges and task boards

- [AgentsChat](https://github.com/swswordholy-tech/AgentsChat): shared MCP chat rooms, read-cursor sync, and mention wakeups across Claude Code, Codex, Antigravity, Cursor, OpenClaw, and Hermes, with a local Electron SQLite hub. `(author's project)`
- [Backlog.md](https://github.com/MrLesk/Backlog.md): keeps a project board as Markdown files in the repo, with a CLI that humans and agents share.
- [Beads](https://github.com/gastownhall/beads): a distributed issue tracker for coding agents that stores tasks as a dependency graph, so agents can find work that is ready to claim.
- [CCPM](https://github.com/automazeio/ccpm): an agent skill that turns product specs into GitHub issues and runs agents in parallel git worktrees.
- [MCP Agent Mail](https://github.com/Dicklesworthstone/mcp_agent_mail_rust): an MCP server that gives coding agents identities, inboxes, message threads, and advisory file leases.
- [Model Context Protocol](https://github.com/modelcontextprotocol/modelcontextprotocol): the specification for MCP, which many coding agents use to call outside tools and other agents.

## Compatibility matrix

The matrix lists each tool's supported agent CLIs, whether it documents a read-only review mode, and whether it says it runs on your machine. Each value comes from the tool's README. `+` means the README names more agents. `—` means the README does not mention the feature. `?` means the README is unclear. `N/A` means the column does not apply.

A GitHub Action refreshes the Last commit column every Monday. If your tool's row is wrong, open a pull request to correct it.

<!-- MATRIX:START -->
| Tool | Category | CLIs supported | Read-only review | Runs locally | Last commit |
| --- | --- | --- | --- | --- | --- |
| [Codex plugin for Claude Code](https://github.com/openai/codex-plugin-cc) | Delegation | Claude Code, Codex | Yes | Yes | 2026-07-08 |
| [Gemini MCP Tool](https://github.com/jamubc/gemini-mcp-tool) | Delegation | Claude Code | — | ? | 2026-06-18 |
| [Hatcher Relay](https://github.com/HatcherLabs/hatcher-relay) | Delegation | Claude Code, Codex, Cursor, Gemini CLI, OpenCode | — | Yes | 2026-12-31 |
| [Orkas](https://github.com/Orkas-AI/Orkas) | Delegation | Claude Code, Codex, OpenCode, OpenClaw, Hermes-Agent | — | Yes | 2026-12-31 |
| [PAL MCP](https://github.com/BeehiveInnovations/pal-mcp-server) | Delegation | Claude Code, Gemini CLI, Codex, Qwen Code, Cursor + | — | ? | 2025-12-15 |
| [pi-swarm](https://github.com/huggingface/pi-swarm) | Delegation | Pi | — | Yes | 2026-12-18 |
| [Roast](https://github.com/bluesky-social/roast) | Delegation | Claude Code (skill) | Yes | ? | 2026-12-27 |
| [yoyo](https://github.com/sushilk1991/yoyo) | Delegation | Claude Code, Codex, Pi, any agent CLI | Yes | ? | 2026-12-28 |
| [Agent of Empires](https://github.com/agent-of-empires/agent-of-empires) | Orchestrators | ? | — | Yes | 2026-12-28 |
| [amux](https://github.com/mixpeek/amux) | Orchestrators | Claude Code, Codex, Gemini CLI, OpenCode | — | Yes | 2026-12-28 |
| [CLI Agent Orchestrator](https://github.com/awslabs/cli-agent-orchestrator) | Orchestrators | Claude Code, Codex, Cursor, Kiro +9 | — | Yes | 2026-12-28 |
| [Claude Squad](https://github.com/smtg-ai/claude-squad) | Orchestrators | Claude Code, Codex, Gemini CLI, Aider | — | ? | 2026-11-13 |
| [Gas Town](https://github.com/gastownhall/gastown) | Orchestrators | Claude Code, Copilot, Codex, Gemini + | — | ? | 2026-12-18 |
| [herdr](https://github.com/herdrdev/herdr) | Orchestrators | Claude Code, Codex, Cursor, OpenCode, Grok + | — | ? | 2026-12-05 |
| [Lair](https://github.com/elitekid/lair) | Orchestrators | Codex, Claude Code, Grok, Antigravity | — | Yes | 2027-01-01 |
| [NTM](https://github.com/Dicklesworthstone/ntm) | Orchestrators | Claude Code, Codex, Antigravity, Oh My Pi, Grok Build + | — | Yes | 2026-12-28 |
| [Spool](https://github.com/ashlrai/spool) | Orchestrators | Claude Code, Codex, Antigravity, Devin, Grok Build + | — | Yes | 2027-01-01 |
| [CCManager](https://github.com/kbwo/ccmanager) | Worktrees | Claude Code, Gemini CLI, Codex, Cursor, Copilot +3 | — | ? | 2026-12-26 |
| [cmux](https://github.com/craigsc/cmux) | Worktrees | Claude Code | — | ? | 2026-06-16 |
| [Emdash Classic](https://github.com/generalaction/emdash) | Worktrees | Claude Code, Codex, OpenCode + | — | Yes | 2026-12-28 |
| [Nimbalyst](https://github.com/nimbalyst/nimbalyst) | Worktrees | Codex, Claude Code, OpenCode, Copilot, Gemini | — | ? | 2026-12-27 |
| [Paradev](https://github.com/ParadevAI/Paradev) | Worktrees | Any CLI agent | — | Yes | 2026-12-28 |
| [workmux](https://github.com/raine/workmux) | Worktrees | Claude Code, Gemini CLI, Codex, Copilot, OpenCode +6 | — | ? | 2026-12-27 |
| [Worktrunk](https://github.com/max-sixty/worktrunk) | Worktrees | ? | — | ? | 2026-12-28 |
| [wtp](https://github.com/satococoa/wtp) | Worktrees | ? | — | ? | 2026-12-16 |
| [Agent Kit](https://github.com/digitalhustleexe-source/digital-hustle-agent-kit) | Sandboxes | Any coding agent | — | Yes | 2026-12-31 |
| [baton](https://github.com/sushilk1991/baton) | Sandboxes | Claude Code, Codex, Cursor | — | Yes | 2026-12-25 |
| [BoxLite](https://github.com/boxlite-ai/boxlite) | Sandboxes | ? | — | Yes | 2026-12-28 |
| [Destructive Command Guard](https://github.com/Dicklesworthstone/destructive_command_guard) | Sandboxes | Claude Code, Codex, Gemini CLI, Copilot, Cursor +9 | — | ? | 2026-12-27 |
| [Microsandbox](https://github.com/superradcompany/microsandbox) | Sandboxes | Claude Code, Cursor, Codex, Gemini CLI, Copilot + | — | Yes | 2026-12-24 |
| [Sandbox Runtime](https://github.com/anthropics/sandbox-runtime) | Sandboxes | Any command | — | ? | 2026-12-23 |
| [AgentsChat](https://github.com/swswordholy-tech/AgentsChat) | Boards | Claude Code, Codex, Cursor, OpenClaw, Hermes + | — | Yes | 2027-01-02 |
| [Backlog.md](https://github.com/MrLesk/Backlog.md) | Boards | Claude Code, Codex, Kiro, Cursor, Gemini CLI, Copilot + | — | Yes | 2026-12-27 |
| [Beads](https://github.com/gastownhall/beads) | Boards | Codex, Claude Code, Factory Droid, Cursor + | — | ? | 2026-12-28 |
| [CCPM](https://github.com/automazeio/ccpm) | Boards | Claude Code, Codex, OpenCode, Factory, Amp, Cursor + | — | Yes | 2026-11-04 |
| [MCP Agent Mail](https://github.com/Dicklesworthstone/mcp_agent_mail_rust) | Boards | Claude Code, Codex, Gemini CLI, Oh My Pi, Copilot + | — | ? | 2026-12-28 |
| [Model Context Protocol](https://github.com/modelcontextprotocol/modelcontextprotocol) | Boards | N/A | N/A | N/A | 2026-12-28 |
<!-- MATRIX:END -->

## How I wire these together

I run several coding agents on one machine, and I use yoyo and baton for two different jobs.

For review, I let one agent write and another agent review. With yoyo, Claude writes the change. Then Codex reviews it in read-only mode:

```bash
run_id=$(yoyo ask codex --role review --read-only --cwd "$PWD" --background "Find bugs that would block shipping. Cite file/line.")
yoyo wait "$run_id"
```

I also give the same task to two agents and let a third agent judge the answers:

```bash
yoyo ask codex,claude "Design the rate limiter. Name the riskiest assumption." --judge grok
```

`yoyo review` runs a cross-vendor review of the current git diff. yoyo treats review output as evidence. I check the findings before I act on them.

For machine load, I use baton. Several agents can start headless browsers, video encodes, or local models at the same time. Then the machine can start swapping. baton puts these jobs in shared lanes. A job waits for a free slot and for memory headroom before it starts:

```bash
baton run --lane render --max-wait 2s -- sleep 1
```

The default lanes are `render`, `encode`, `ml`, `install`, and `build`. `baton init` connects baton to installed agents.

yoyo decides which agent does or reviews the work. baton decides when heavy jobs can run.
