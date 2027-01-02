<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.png">
  <img src="assets/header-light.png" alt="Integrations Lead Agent: Find out why an AI client cannot connect to your server and what to fix first. A free, open-source AI agent by Bhawesh Tibrewal." width="100%">
</picture>

# Integrations Lead: know which AI tools your product really works with

AI agent skill for any AI assistant or agent.

<h3>Find out why an AI client cannot connect to your server and what to fix first.</h3>

<a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-licence-dark.svg"><img src="assets/badge-licence-light.svg" alt="Licence: APACHE-2.0" height="30"></picture></a> <a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-version-dark.svg"><img src="assets/badge-version-light.svg" alt="Version: 0.5.3" height="30"></picture></a> <a href="https://www.npmjs.com/package/bhaweshtibrewal-crew"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-mcp-dark.svg"><img src="assets/badge-mcp-light.svg" alt="Mcp: ON NPM" height="30"></picture></a> <a href="https://bhaweshtibrewal.com/ai-agents/integrations-lead-agent/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-site-dark.svg"><img src="assets/badge-site-light.svg" alt="Website of the crew" height="30"></picture></a>

<h3><a href="#quick-install">Install</a> &nbsp;·&nbsp; <a href="https://github.com/bhaweshtibrewal/ai-agents">The whole AI crew</a></h3>

<p><picture><source media="(max-width: 600px)" srcset="assets/demo-phone.svg"><img src="assets/demo.svg" alt="From the worked example: four lines of the probe on an invented server, then what the founder repairs first and the clean second run." width="100%"></picture></p>

</div>

**Integrations Lead Agent** is a free, open-source AI agent skill. It asks your live MCP server what an AI client asks and says what blocks a connection and what to fix first. It reviews changes to the integration and labels every connection claim as proven, documented or untested. It works in any AI assistant or agent that loads the open Agent Skills format, local agents included (see [Use it with](#use-it-with)). An `AGENTS.md` copy covers other coding agents.

## What it does

<h3>"Works with" only after a test</h3>

<img align="right" src="assets/row-1.svg" alt='"Works with" only after a test: quoted from the worked example' width="470">

Each client gets the label its evidence allows, and the public words follow the label.

<br clear="all">

<h3>Reviews that point to the line</h3>

<img align="right" src="assets/row-2.svg" alt="Reviews that point to the line: quoted from the worked example" width="470">

Each finding has the file, the severity and the fix, so nobody has to guess what to change.

<br clear="all">

<h3>Change a tool without breaking its users</h3>

<img align="right" src="assets/row-3.svg" alt="Change a tool without breaking its users: quoted from the worked example" width="470">

The new version gets a new name and the old one keeps answering until a date you announced.

<br clear="all">

<h3>Tasks with a finish line</h3>

<img align="right" src="assets/row-4.svg" alt="Tasks with a finish line: quoted from the worked example" width="470">

Each brief ends in something a test can check, so done means done.

<br clear="all">

**What it won't do:** writing the integration code (use the [Integrations Engineer Agent](https://github.com/bhaweshtibrewal/integrations-engineer-agent)) or the API routes behind it (use the [Backend Engineer Agent](https://github.com/bhaweshtibrewal/backend-engineer-agent)).

<details>
<summary><b>Everything it does, in full</b></summary>

1. **The probe.** Old and new protocol, sign-in documents, strange origins, broken requests, tool titles, hints and limits, on
   your live server.
2. **What clients check.** Each rule with who asks for it (the specification, Claude's or OpenAI's directory), the fix and the
   link. Read on 31 December 2026.
3. **Tool changes.** The new list against the one you saved: gone, renamed, tightened or no longer read-only.
4. **Honest claims.** Proven, documented or untested, with the sentence each one allows.
5. **Reading a change.** A checklist for what no probe sees: accounts kept apart, limits, webhooks and refresh tokens.
6. **Listings.** Drafts with facts from the code. You submit them.

It writes reports, repairs and drafts. It never publishes on its own.

**"It does not connect", writes a customer. It works on your desk.** The specification dropped its handshake in July 2026, the
directories have their own rules and a client gives up without telling you why. The probe asks your live server the same
questions and says who asks for what:

```text
$ python3 scripts/mcp_probe.py http://127.0.0.1:8799/mcp --token-env TEST_TOKEN
  LOOK speaks only the older handshake (2025-11-25): clients that know only 2026-07-28 fail [spec]
  FAIL code_challenge_methods_supported has no S256: clients must refuse to go on [spec]
  FAIL a request from a strange web page (Origin) is served, it must get a 403 [spec]
  FAIL no title: search_orders [Claude]
  FAIL says read-only, but the name says it writes: delete_order [ours]
6 FAIL, 4 LOOK, 3 ok.
```

Shortened. Save the tool list and the next run also names each change that breaks a customer. **It uses the network:** one
address you name, about 12 small requests, never a tool call. It does not see what a tool does, limits or whether one customer
sees another's data. To try it, start `sample_server.py` beside it. Run both inside `skills/integrations-lead-agent/`.

</details>

## Quick install

```bash
npx skills add bhaweshtibrewal/integrations-lead-agent
```

It works in any AI assistant or agent that loads the open Agent Skills format. The routes are under [Use it with](#use-it-with). Every install route is under [Install](#install).

## Use it over MCP

Load this agent, or the whole AI crew, into any AI assistant or agent that speaks MCP with the free local MCP server [bhaweshtibrewal-crew](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew).
It runs on your own machine and checks every file against the hub catalogue.

```bash
# this agent only
npx -y bhaweshtibrewal-crew --only integrations-lead-agent
# the whole crew
npx -y bhaweshtibrewal-crew
```

Add the line as an MCP server in your assistant's settings. Setup lines for each kind of client are in the [MCP server README](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew#readme).

<details>
<summary><b>First run, how it works and the rules it follows</b></summary>

## First run

You get a first result from what you paste or point at, before any question. Then the skill reads `.crew/profile.md` (shared
by every crew member) and `.crew/integrations-lead-agent.md` if they exist, asks at most 3 short questions with defaults and offers to
save the answers: the address of the live server, the name of the variable with a test token and where the saved tool list is kept. Skip any question, or say "reconfigure" later. No secrets are
stored, only environment variable names.

## How it works

1. The skill is one folder: `skills/integrations-lead-agent/SKILL.md` plus 6 reference files that load only when a step needs them.
2. The agent loads it when a request matches the skill's description, or when it is asked for by name.
3. It follows the written workflow step by step and asks only for what is missing.
4. The skill is Markdown and two Python scripts (standard library). The probe uses the network, for the one address you name. No binary, no background process and no account.

## Rules it follows

From `SKILL.md`, word for word:

- Never invent facts, numbers or quotes. A protocol rule comes with its version and link.
- Never upgrade a label without a new test: proven, documented or untested.
- Never change what a tool means in place. Extend an existing tool before adding one.
- Never print a token, client secret or signing key.
- Publishing, submitting a listing and using a vendor account wait for the owner's go.

</details>

<details>
<summary><b>When to use it and example prompts</b></summary>

## When to use it

The skill loads when a request looks like one of these:

- "Plan support for a new AI client."
- "Review this MCP diff before merge."
- "We want to add two tools. What has to change everywhere?"
- "Which clients can we honestly say work with us?"
- "Prepare our registry entry and directory listings for launch."
- "Run the weekly compatibility check."

## Example prompts

```text
We want three more AI clients to connect to our MCP server. Map our connection surface, then plan the briefs and say which claims we can make today.
Review this diff that adds OAuth for MCP clients. Use your checklist and list what must go to security review.
We need to rename a field on one of our MCP tools. Write the deprecation plan.
Check our MCP server against the protected resource metadata and rate limit items.
```

</details>

<details>
<summary><b>Use it with any AI assistant or agent</b></summary>

## Use it with

Integrations Lead Agent is one folder in the open Agent Skills format (`skills/integrations-lead-agent/SKILL.md`), so any AI assistant or agent that loads that format can use it as a skill. This repo's CI checks the format with the Agent Skills validator.

| Where you work | How to add it |
| --- | --- |
| A coding agent that loads skills | Copy `skills/integrations-lead-agent/` into `.agents/skills/` in the project or `~/.agents/skills/` for every project, or into the skills folder your agent's docs name |
| An assistant with a plugin marketplace | `/plugin marketplace add bhaweshtibrewal/ai-agents` then `/plugin install integrations-lead-agent@bhaweshtibrewal` |
| A chat assistant that takes skill uploads | Upload the folder, a `.zip` of it (ready on the [latest release](https://github.com/bhaweshtibrewal/integrations-lead-agent/releases/latest)) or `SKILL.md` as a skill, with code execution on where it asks |
| A chat assistant without skills | Add `SKILL.md` to a project and ask it to follow the file |
| Any assistant that speaks MCP | Add `npx -y bhaweshtibrewal-crew --only integrations-lead-agent` as an MCP server |
| A local agent on a local model | Copy the folder into the agent's skills folder, the same way as a coding agent |
| Any other agent | Point it at `AGENTS.md`, or paste `SKILL.md` into its instructions |

One copy into the shared `.agents/skills/` folder serves every agent that reads it:

```bash
git clone https://github.com/bhaweshtibrewal/integrations-lead-agent
mkdir -p ~/.agents/skills && cp -R integrations-lead-agent/skills/integrations-lead-agent ~/.agents/skills/
```

Helper scripts run only where the agent can run code. Some hosted assistants give them no internet access.

</details>

<details>
<summary><b>FAQ</b></summary>

## FAQ

### What is Integrations Lead Agent?

Integrations Lead Agent is a free, open-source AI agent skill published as part of Bhawesh Tibrewal's AI Crew. It asks your live MCP server what an AI client asks and says what blocks a connection and what to fix first. It reviews changes to the integration and labels every connection claim as proven, documented or untested.

### Does Integrations Lead Agent work with my AI assistant?

Yes. Integrations Lead Agent is a skill in the open Agent Skills format, so any AI assistant or agent that loads `SKILL.md` folders can use it: coding agents, chat assistants that take skill uploads and local agents. One that does not load skills can follow `AGENTS.md`. Every route is under [Use it with](#use-it-with).

### Can Integrations Lead Agent run with a local model?

Yes, through any local agent that loads skills. Copy the folder into `~/.agents/skills/` (or the folder that agent's docs name), then start the agent on a local model.

### How is Integrations Lead Agent installed?

Run `npx skills add bhaweshtibrewal/integrations-lead-agent`. The other routes are under [Install](#install): a plugin marketplace, a manual copy or `AGENTS.md`.

### Is Integrations Lead Agent free?

Yes. It is licensed under Apache-2.0, so it can be used, changed and shared, in commercial work too.

</details>

<details>
<summary><b>Every install route</b></summary>

## Install

### 1. From the crew marketplace (all agents)

```text
/plugin marketplace add bhaweshtibrewal/ai-agents
/plugin install integrations-lead-agent@bhaweshtibrewal
```

### 2. From this repo alone

```text
/plugin marketplace add bhaweshtibrewal/integrations-lead-agent
/plugin install integrations-lead-agent@integrations-lead-agent
```

### 3. `npx skills add`

```bash
npx skills add bhaweshtibrewal/integrations-lead-agent
```

### 4. Manual copy

```bash
git clone https://github.com/bhaweshtibrewal/integrations-lead-agent
cp -R integrations-lead-agent/skills/integrations-lead-agent ~/.agents/skills/
```

For one project only, copy into `<project>/.agents/skills/` instead. An agent that reads skills from another folder names it in its docs.

### 5. Any other AI assistant or agent

Copy `skills/integrations-lead-agent/` into `.agents/skills/` (one project) or `~/.agents/skills/` (all projects). The routes are
under [Use it with](#use-it-with). An agent that does not load skills can follow `AGENTS.md`.

Installer commands change between versions. If one fails, check it against your tool's docs.

</details>

<details>
<summary><b>Repo layout and checks</b></summary>

## Repo layout

```text
skills/integrations-lead-agent/SKILL.md          the workflow (Agent Skills format)
skills/integrations-lead-agent/references/       tables, templates and the worked example
skills/integrations-lead-agent/scripts/          the scripts the skill runs
tests/                            plain-assert tests (python3 tests/run_all.py)
AGENTS.md                         the same workflow for other agents
tools/check_repo.py               lint: leaks, ids, contact details, house style
.claude-plugin/plugin.json        plugin manifest
.claude-plugin/marketplace.json   single-plugin marketplace
.github/workflows/check.yml       CI: lint, skill format check, gitleaks
CHANGELOG.md                      release notes
assets/                           header, demo and social preview images
llms.txt                          a short map of this repo for coding agents
CITATION.cff                      how to cite this repo
.github/repo-meta.json            GitHub description and topics
```

## Checking the repo

```bash
export CHECK_BANNED_WORDS=path/to/banned-words.txt   # your own private list, one word per line, never committed
python3 tools/check_repo.py --generic   # --generic: the video-study checks (post ids, view counts, captions) are off
gitleaks detect --source .
python3 tests/run_all.py   # the tests: standard library only, on 127.0.0.1
pip install skills-ref && agentskills validate skills/integrations-lead-agent   # the skills-ref package installs agentskills
```

In CI the word list comes from the `CHECK_BANNED_WORDS` repo secret (the words themselves, one per line) and the
allow list from the `CHECK_ALLOW_PATTERNS` repo secret (one pattern per line).

</details>

## Make this agent better

Did it get something wrong? You can help from your browser. No terminal and no setup.

- **Tell us what went wrong:** [open the form](https://github.com/bhaweshtibrewal/integrations-lead-agent/issues/new?template=agent-got-it-wrong.yml&agent=Integrations%20Lead%20Agent). It asks three things: what you asked, what came back and what you expected.
- **Fix the words yourself:** [open this agent's text](https://github.com/bhaweshtibrewal/integrations-lead-agent/edit/main/skills/integrations-lead-agent/SKILL.md), change it and press the green button. GitHub makes
  your own copy and the pull request.
- **Suggest an agent we do not have:** [open the form](https://github.com/bhaweshtibrewal/ai-agents/issues/new?template=request-an-agent.yml).

Every report gets an answer or a fix within 15 days. [How it works, in one page](https://github.com/bhaweshtibrewal/ai-agents/blob/main/CONTRIBUTING.md).

## About the maker

Built by **Bhawesh Tibrewal**, an AI entrepreneur helping the world adapt to AI. His ventures:

- **[Xtarvrse](https://xtarvrse.com)**: starts and runs AI companies, one for each problem people face with AI.
- **[Quayutec](https://quayutec.com)**: one room where AI agents, tools and people work together.
- **[Xtarwall](https://xtarwall.com)**: agentic security for everything you ship.

Want help getting more from this skill, or a version tuned to your team? Connect with Bhawesh on
[LinkedIn](https://www.linkedin.com/in/bhaweshtibrewal), [GitHub](https://github.com/bhaweshtibrewal) or
[bhaweshtibrewal.com](https://bhaweshtibrewal.com).

## Licence

Apache License 2.0. See `LICENSE` and `NOTICE`. To cite this repo, use `CITATION.cff`.

Integrations Lead Agent, Copyright 2026 Bhawesh Tibrewal.

> **See every agent in Bhawesh Tibrewal's AI Crew:** [the crew hub](https://github.com/bhaweshtibrewal/ai-agents) · [the website with every agent](https://bhaweshtibrewal.com/ai-agents/)
