# Changelog

All notable changes to Chief Technology Officer are listed here. Versions follow semantic versioning.

## v0.5.6

Fixes to `truth_sweep.py`. Run it again on a project with more than one environment in its wrangler file.

- Fixed: in a wrangler file with several environments the last value in the file counted as the live one. A switch that is off in `[vars]` and on in `[env.production.vars]` was not reported. Each environment keeps its own value now and the line says which one it is. The same holds for `wrangler.jsonc` and the contexts of `netlify.toml`.
- A switch that differs only in a test environment such as staging is still shown, but no longer counts as a fault.

## v0.5.5

- `truth_sweep.py` reads the name after an empty one. With `KEY_A=` and `KEY_B=` under each other in `.env.example` it did not see `KEY_B` and said it was in no config. The sample app lost one unused empty name, its output is the same.
- It reads the names in `render.yaml` and in lists with `name` and `value`, a bare name in a compose list and settings written on one line such as `vars = { PAY_ON = "true" }`.
- It sees settings that code takes apart: `const { PAY_ON } = process.env`.
- A rare line sign inside a cell no longer ends the tracker. Before, every row under it was left out without a word.
- A proof written as a Markdown link counts as a link. A path that is a folder is named and is never PROVEN LIVE.
- The `placeholder` of a form field is no longer called a stub. A code file over 2 MB is named as not read.

## v0.5.4

- The public text no longer names specific AI tools: it says any AI assistant or agent.
- The checks on GitHub also run on Python 3.9, the Python that comes with a Mac.

## v0.5.3

- The page has a new title: "Chief Technology Officer: know what is really built before you promise it". What it runs in stands in the first line under it.
- New part "Make this agent better": how to report a wrong answer or change the text in the browser, without a terminal.
- `tools/check_repo.py` is the crew's current copy.

## v0.5.2

- Fixed: the crew's hub refused v0.5.1, because the sample app held a file whose name starts with a dot. It is `env.example` in the skill now and the script puts the dot back in a temporary copy.
- New: `truth_sweep.py --sample` reads the invented app, with no other setting. Your own project is read as before, `.env.example` included.

## v0.5.1

- Fixed: `truth_sweep.py` asked `git status` about the folder it checks. A folder that came with its own `.git/config` could start a program on your computer that way. It compares the files with the last commit itself now and starts nothing that config names. A plain `git clone` does not bring such a config, a zip or a copied folder can.
- Fixed: a tracker row whose path is a real `.env` file made the script open that file, although the help says that it never does. The row is NO EVIDENCE now and the file stays closed.
- A file that goes through a git filter, such as Git LFS, is no longer named as "not committed": the script cannot tell without starting the filter.

## v0.5.0

- New: `scripts/truth_sweep.py` checks a tracker against the code: does the file exist, does it still say TODO, is there a recent proof.
  It also finds settings that no config names and switches with two values. It never opens a real `.env` file.
- New: the worked example starts with four things marked done, of which one is live.
- Changed: one person with coding agents is the default. Lanes and briefs for leads are in `references/plan-template.md`.
- `SKILL.md` is shorter and gives a first result before it asks anything.

## v0.4.0

- The worked example is corrected: what it says now follows from its own numbers and sources.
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
- The crew hub is now https://github.com/bhaweshtibrewal/ai-agents. Install from it with `chief-technology-officer-agent@bhaweshtibrewal`.

## v0.1.0

- First draft, scaffolded from the Xtarvrse Skills template.
