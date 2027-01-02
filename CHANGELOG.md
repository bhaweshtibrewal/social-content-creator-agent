# Changelog

All notable changes to Social Content Creator Agent are listed here. Versions follow semantic versioning.

## v0.5.4

- Fixed: a saved answer from `.crew/` won over an option that you typed in its short form. Typing the start of an option now counts the same as typing it in full.

## v0.5.3

Script fixes only. Each has a test that failed before and passes now.

- Fixed: `source_check.py` read "two hundred" as two numbers (2 and 100), so a draft that said "two hundred shops" next to notes with "200 shops" was flagged. "Two hundred", "a hundred" and "three thousand" are now one number each.
- Fixed: `count_chars.py linkedin` counted a post written with single line breaks as one long hook. The hook is now the text before the first blank line, at most its first three lines, as LinkedIn shows it.
- Fixed: `count_chars.py` counted an empty file as fine and stopped with a Python error on a file that is not plain UTF-8 text. Both now exit 2 with a plain message, since nothing was counted.

## v0.5.2

- The public text no longer names specific AI tools: it says any AI assistant or agent.
- The checks on GitHub also run on Python 3.9, the Python that comes with a Mac.

## v0.5.1

- The page has a new title: "Social Content Creator: posts that sound like you, with facts that are yours". What it runs in stands in the first line under it.
- New part "Make this agent better": how to report a wrong answer or change the text in the browser, without a terminal.
- `tools/check_repo.py` is the crew's current copy.

## v0.5.0

- `references/hooks-playbook.md` is new: a five-question interview that gets the raw material out of a founder and thirty first lines, weak next to strong, sorted by what you have.
- New `scripts/source_check.py`: names every number, name, quote and big claim in a draft that your notes do not have.
- `SKILL.md` is shorter and works without a brief. It gives a finished post first. Setup is optional.
- The worked example opens with five answers turned into one post, with the script's output for a made-up draft and for the real one.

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
- `examples/`: the input files of the runs in the README, so you can repeat them.
- The crew hub is now https://github.com/bhaweshtibrewal/ai-agents. Install from it with `social-content-creator-agent@bhaweshtibrewal`.

## v0.1.0

- First draft, scaffolded from the Xtarvrse Skills template.
