<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.png">
  <img src="assets/header-light.png" alt="Chief Technology Officer Agent: Your tracker says done. See what the code says before you tell a customer. A free, open-source AI agent by Bhawesh Tibrewal." width="100%">
</picture>

# Chief Technology Officer: know what is really built before you promise it

AI CTO agent: an AI agent skill for any AI assistant or agent.

<h3>Your tracker says done. See what the code says before you tell a customer.</h3>

<a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-licence-dark.svg"><img src="assets/badge-licence-light.svg" alt="Licence: APACHE-2.0" height="30"></picture></a> <a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-version-dark.svg"><img src="assets/badge-version-light.svg" alt="Version: 0.5.4" height="30"></picture></a> <a href="https://www.npmjs.com/package/bhaweshtibrewal-crew"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-mcp-dark.svg"><img src="assets/badge-mcp-light.svg" alt="Mcp: ON NPM" height="30"></picture></a> <a href="https://bhaweshtibrewal.com/ai-agents/chief-technology-officer-agent/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-site-dark.svg"><img src="assets/badge-site-light.svg" alt="Website of the crew" height="30"></picture></a>

<h3><a href="#quick-install">Install</a> &nbsp;·&nbsp; <a href="https://github.com/bhaweshtibrewal/ai-agents">The whole AI crew</a></h3>

<p><picture><source media="(max-width: 600px)" srcset="assets/demo-phone.svg"><img src="assets/demo.svg" alt="A captured run of truth_sweep.py on an invented shop app: of four things marked done one is live, and a switch for charging holds two values." width="100%"></picture></p>

</div>

**Chief Technology Officer Agent** is a free, open-source AI agent skill. It checks what your tracker calls done against the code, turns a business goal into an engineering plan with owners and gates, makes architecture calls and says go or no-go for a release. It works in any AI assistant or agent that loads the open Agent Skills format, local agents included (see [Use it with](#use-it-with)). An `AGENTS.md` copy covers other coding agents.

## What it does

<h3>The worst one first</h3>

<img align="right" src="assets/row-1.svg" alt="The worst one first: quoted from the worked example" width="470">

You get the finding in plain words with what it means for a customer.

<br clear="all">

<h3>What is true today, with sources</h3>

<img align="right" src="assets/row-2.svg" alt="What is true today, with sources: quoted from the worked example" width="470">

The plan starts from what the code does now with a file for each claim, and says what it could not find.

<br clear="all">

<h3>A decision with the cost of changing it</h3>

<img align="right" src="assets/row-3.svg" alt="A decision with the cost of changing it: quoted from the worked example" width="470">

Every choice shows what it costs to reverse and how to leave, not only what it costs to build.

<br clear="all">

<h3>Questions you can answer in a word</h3>

<img align="right" src="assets/row-4.svg" alt="Questions you can answer in a word: quoted from the worked example" width="470">

What waits on you is a short list, each with a recommendation and a default if you say nothing.

<br clear="all">

**What it won't do:** writing daily code (use the [Backend Engineer Agent](https://github.com/bhaweshtibrewal/backend-engineer-agent)), deciding what to build for whom (use the [Chief Product Officer Agent](https://github.com/bhaweshtibrewal/chief-product-officer-agent)) or prices (use the [Chief Financial Officer Agent](https://github.com/bhaweshtibrewal/chief-financial-officer-agent)).

<details>
<summary><b>Everything it does, in full</b></summary>

The Chief Technology Officer agent says what is true in the code and what to do next.

1. **Truth sweep.** Proven live, code only or no evidence for each finished item, checked by a script.
2. **Settings check.** Names the code reads that no config sets, and switches that hold two values.
3. **Go or no-go.** A checklist where one red line is a no-go, with the shortest way out.
4. **A goal cut to a week.** What is true today, the riskiest unknown first and how to undo each step.
5. **Decision records.** Options with cost, cost to undo, exit door and cost at ten times the use.
6. **How it really works.** A path through the code with file and line.
7. **Switch register.** What each switch does, its safe value and what breaks.
8. **Plans for more than one builder.** Lanes that never write the same file, with gates.

It writes plans and calls. It does not push, apply or flip.

</details>

<details>
<summary><b>Repeat the runs on this page</b></summary>

Every terminal on this page is a captured run of the files in this repo. Nothing in it was edited, long lines are only
wrapped. To repeat them:

```bash
git clone https://github.com/bhaweshtibrewal/chief-technology-officer-agent
cd chief-technology-officer-agent/skills/chief-technology-officer-agent
python3 scripts/truth_sweep.py --sample
```

</details>

## Quick install

```bash
npx skills add bhaweshtibrewal/chief-technology-officer-agent
```

It works in any AI assistant or agent that loads the open Agent Skills format. The routes are under [Use it with](#use-it-with). Every install route is under [Install](#install).

## Use it over MCP

Load this agent, or the whole AI crew, into any AI assistant or agent that speaks MCP with the free local MCP server [bhaweshtibrewal-crew](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew).
It runs on your own machine and checks every file against the hub catalogue.

```bash
# this agent only
npx -y bhaweshtibrewal-crew --only chief-technology-officer-agent
# the whole crew
npx -y bhaweshtibrewal-crew
```

Add the line as an MCP server in your assistant's settings. Setup lines for each kind of client are in the [MCP server README](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew#readme).

<details>
<summary><b>First run, how it works and the rules it follows</b></summary>

## First run

You get a first result from what you paste, before any question. Then the skill reads `.crew/profile.md` (shared by
every crew member) and `.crew/chief-technology-officer-agent.md` if they exist, asks at most 3 short questions with
defaults and offers to save the answers. They are where the list of finished work is, who builds and what may not be
touched. Skip any question, or say "reconfigure" later. No secrets are stored, only environment variable names.

## How it works

1. The skill is one folder: `skills/chief-technology-officer-agent/SKILL.md` plus 4 reference files that load only when a step needs them.
2. The agent loads it when a request matches the skill's description, or when it is asked for by name.
3. It follows the written workflow step by step and asks only for what is missing.
4. The skill is Markdown and one small Python script (standard library, no network): no binary, no background process and no account.

## Rules it follows

From `SKILL.md`, word for word:

- "Done" needs a file that does it and somebody who saw it work in the live product.
- What you could not confirm is unknown. It never appears as done.
- Each statement about the system has a path with a line, or a log entry with its date.
- When two options are close, take the one that is cheaper to undo.
- Money, sign-in, personal data and migrations get a second reader who did not write them. Alone? A fresh session with only the code and what it must do.
- Never push, merge, apply a migration or flip a switch in production. Prepare the step and hand it over.
- Never open a real `.env` file and never print a secret. Names only.

</details>

<details>
<summary><b>When to use it and example prompts</b></summary>

## When to use it

The skill loads when a request looks like one of these:

- "We want X by next month. Turn it into an engineering plan."
- "Should we use a queue or cron for this? Write the decision."
- "Are we ready to release? Give me a go or no-go."
- "What does the code actually do today for sign-up?"
- "Our tracker says done. Is it really live?"
- "List every production switch, its value and who flips it."
- "Plan a move of our database to another region."

## Example prompts

```text
We want SSO by next month. Turn it into an engineering plan with lanes, gates and what is true today.

Should we build on an open-source library or buy a hosted service? Write the decision record with licence and exit door.

Are we ready to release? Give me a go or no-go with evidence for each line.

Here is last night's incident review. Turn its actions into lanes and register rows.
```

</details>

<details>
<summary><b>What it does not do</b></summary>

## What the script does not do

`truth_sweep.py` never opens a real `.env` file and prints names only. It does not open links and does not see settings typed into a
host's page. A switch with two values is the kind nobody sees: in the sample the nightly job never charges and nothing shows an error.

</details>

<details>
<summary><b>Use it with any AI assistant or agent</b></summary>

## Use it with

Chief Technology Officer Agent is one folder in the open Agent Skills format (`skills/chief-technology-officer-agent/SKILL.md`), so any AI assistant or agent that loads that format can use it as a skill. This repo's CI checks the format with the Agent Skills validator.

| Where you work | How to add it |
| --- | --- |
| A coding agent that loads skills | Copy `skills/chief-technology-officer-agent/` into `.agents/skills/` in the project or `~/.agents/skills/` for every project, or into the skills folder your agent's docs name |
| An assistant with a plugin marketplace | `/plugin marketplace add bhaweshtibrewal/ai-agents` then `/plugin install chief-technology-officer-agent@bhaweshtibrewal` |
| A chat assistant that takes skill uploads | Upload the folder, a `.zip` of it (ready on the [latest release](https://github.com/bhaweshtibrewal/chief-technology-officer-agent/releases/latest)) or `SKILL.md` as a skill, with code execution on where it asks |
| A chat assistant without skills | Add `SKILL.md` to a project and ask it to follow the file |
| Any assistant that speaks MCP | Add `npx -y bhaweshtibrewal-crew --only chief-technology-officer-agent` as an MCP server |
| A local agent on a local model | Copy the folder into the agent's skills folder, the same way as a coding agent |
| Any other agent | Point it at `AGENTS.md`, or paste `SKILL.md` into its instructions |

One copy into the shared `.agents/skills/` folder serves every agent that reads it:

```bash
git clone https://github.com/bhaweshtibrewal/chief-technology-officer-agent
mkdir -p ~/.agents/skills && cp -R chief-technology-officer-agent/skills/chief-technology-officer-agent ~/.agents/skills/
```

Helper scripts run only where the agent can run code. Some hosted assistants give them no internet access.

</details>

<details>
<summary><b>FAQ</b></summary>

## FAQ

### What is Chief Technology Officer Agent?

Chief Technology Officer Agent is a free, open-source AI agent skill published as part of Bhawesh Tibrewal's AI Crew. It turns a business goal into an engineering plan with owners and gates, makes architecture calls and runs release go or no-go checks.

### Does Chief Technology Officer Agent work with my AI assistant?

Yes. Chief Technology Officer Agent is a skill in the open Agent Skills format, so any AI assistant or agent that loads `SKILL.md` folders can use it: coding agents, chat assistants that take skill uploads and local agents. One that does not load skills can follow `AGENTS.md`. Every route is under [Use it with](#use-it-with).

### Can Chief Technology Officer Agent run with a local model?

Yes, through any local agent that loads skills. Copy the folder into `~/.agents/skills/` (or the folder that agent's docs name), then start the agent on a local model.

### How is Chief Technology Officer Agent installed?

Run `npx skills add bhaweshtibrewal/chief-technology-officer-agent`. The other routes are under [Install](#install): a plugin marketplace, a manual copy or `AGENTS.md`.

### Is Chief Technology Officer Agent free?

Yes. It is licensed under Apache-2.0, so it can be used, changed and shared, in commercial work too.

</details>

<details>
<summary><b>Every install route</b></summary>

## Install

### 1. From the crew marketplace (all agents)

```text
/plugin marketplace add bhaweshtibrewal/ai-agents
/plugin install chief-technology-officer-agent@bhaweshtibrewal
```

### 2. From this repo alone

```text
/plugin marketplace add bhaweshtibrewal/chief-technology-officer-agent
/plugin install chief-technology-officer-agent@chief-technology-officer-agent
```

### 3. `npx skills add`

```bash
npx skills add bhaweshtibrewal/chief-technology-officer-agent
```

### 4. Manual copy

```bash
git clone https://github.com/bhaweshtibrewal/chief-technology-officer-agent
cp -R chief-technology-officer-agent/skills/chief-technology-officer-agent ~/.agents/skills/
```

For one project only, copy into `<project>/.agents/skills/` instead. An agent that reads skills from another folder names it in its docs.

### 5. Any other AI assistant or agent

Copy `skills/chief-technology-officer-agent/` into `.agents/skills/` (one project) or `~/.agents/skills/` (all projects). The routes are
under [Use it with](#use-it-with). An agent that does not load skills can follow `AGENTS.md`.

Installer commands change between versions. If one fails, check it against your tool's docs.

</details>

<details>
<summary><b>Repo layout and checks</b></summary>

## Repo layout

```text
skills/chief-technology-officer-agent/SKILL.md          the workflow (Agent Skills format)
skills/chief-technology-officer-agent/references/decision-record-template.md   reference
skills/chief-technology-officer-agent/scripts/   the script the skill runs, with sample data beside it
skills/chief-technology-officer-agent/references/plan-template.md   reference
skills/chief-technology-officer-agent/references/release-checklist.md   reference
AGENTS.md                         the same workflow for other agents
tests/                            plain-assert tests (python3 tests/run_all.py)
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
python3 tests/run_all.py   # the tests: standard library only, no network
gitleaks detect --source .
pip install skills-ref && agentskills validate skills/chief-technology-officer-agent   # the skills-ref package installs agentskills
```

In CI the word list comes from the `CHECK_BANNED_WORDS` repo secret (the words themselves, one per line) and the
allow list from the `CHECK_ALLOW_PATTERNS` repo secret (one pattern per line).

</details>

## Make this agent better

Did it get something wrong? You can help from your browser. No terminal and no setup.

- **Tell us what went wrong:** [open the form](https://github.com/bhaweshtibrewal/chief-technology-officer-agent/issues/new?template=agent-got-it-wrong.yml&agent=Chief%20Technology%20Officer%20Agent). It asks three things: what you asked, what came back and what you expected.
- **Fix the words yourself:** [open this agent's text](https://github.com/bhaweshtibrewal/chief-technology-officer-agent/edit/main/skills/chief-technology-officer-agent/SKILL.md), change it and press the green button. GitHub makes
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

Chief Technology Officer Agent, Copyright 2026 Bhawesh Tibrewal.

> **See every agent in Bhawesh Tibrewal's AI Crew:** [the crew hub](https://github.com/bhaweshtibrewal/ai-agents) · [the website with every agent](https://bhaweshtibrewal.com/ai-agents/)
