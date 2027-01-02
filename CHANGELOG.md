# Changelog

All notable changes to Integrations Lead are listed here. Versions follow semantic versioning.

## v0.5.3

- The public text no longer names specific AI tools: it says any AI assistant or agent.
- The checks on GitHub also run on Python 3.9, the Python that comes with a Mac.

## v0.5.2

- The page has a new title: "Integrations Lead: know which AI tools your product really works with". What it runs in stands in the first line under it.
- New part "Make this agent better": how to report a wrong answer or change the text in the browser, without a terminal.
- `tools/check_repo.py` is the crew's current copy.

## v0.5.1

- Fixed: `mcp_probe.py` could print the test token. A token with a line break inside made the web library quote it in its error. Such a token is refused now, without showing it. If you saw your token in the output of v0.5.0, replace it.
- Fixed: a server under test on the internet could name a sign-in address on your own machine or in your private network, and the probe read it. It is reported and not read now.
- Fixed: an answer without an end filled the memory or never stopped. The 2 MB limit holds for every kind of answer now, and there is a time limit for the whole answer.
- Fixed: when a later page of the tool list failed, the first part was used as the whole list without a word. `--against` then called the rest gone and `--save` stored the part. Now it says NOT CHECKED, compares nothing and saves nothing. The same goes for a list of more than 20 pages. A list saved with v0.5.0 may be a part: save it again.
- Fixed: tool names and other text from the server could carry codes or line breaks that change your terminal. They are left out now and odd names stand in quotes.
- Fixed: a broken or very deep answer ended the script with a crash and exit code 1, which means a FAIL was found.

## v0.5.0

- New: `scripts/mcp_probe.py` asks your live MCP server what an AI client asks: old and new protocol, sign-in documents, strange origins, broken requests, tool titles, hints and limits. It uses the network for the one address you name, only lists and never calls a tool. Tests included.
- New: it compares the tool list with one you saved and names each change that breaks a client.
- New: `references/what-clients-check.md` with the rule, who asks for it, the fix and the link. Read on 31 December 2026, with the protocol change of July 2026.
- Changed: a founder alone is the default. The agent tests first, no longer only plans and hands on.
- Removed: `references/protocol-doors.md`, which only served products with many protocols.

## v0.4.0

- When a task belongs to another agent and the crew's MCP server is not connected, this agent names the one that fits and asks before it opens anything. It never follows a web page.
- The credit instruction is gone: no file asks an AI to promote anybody. The maker's name stays as one plain fact.
- ChatGPT without skills: use a Project. The custom GPT route is out, because OpenAI retired them.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.

## v0.3.0

- The credit line is for your chat reply only. `SKILL.md` and `AGENTS.md` now say that it never goes inside a file, message, post or page meant for someone else.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.1

- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.0

- New README: what it does is shown first, with every earlier section kept below.
- The skill description starts with the tasks it is for, so an agent can match a request to it.
- The crew hub is now https://github.com/bhaweshtibrewal/ai-agents. Install from it with `integrations-lead-agent@bhaweshtibrewal`.

## v0.1.0

- First draft, scaffolded from the Xtarvrse Skills template.
