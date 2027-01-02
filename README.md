<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.png">
  <img src="assets/header-light.png" alt="Social Content Creator Agent: Five questions, then a post where every number, name and quote is yours. A free, open-source AI agent by Bhawesh Tibrewal." width="100%">
</picture>

# Social Content Creator: posts that sound like you, with facts that are yours

AI social media post writer: an AI agent skill for any AI assistant or agent.

<h3>Five questions, then a post where every number, name and quote is yours.</h3>

<a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-licence-dark.svg"><img src="assets/badge-licence-light.svg" alt="Licence: APACHE-2.0" height="30"></picture></a> <a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-version-dark.svg"><img src="assets/badge-version-light.svg" alt="Version: 0.5.2" height="30"></picture></a> <a href="https://www.npmjs.com/package/bhaweshtibrewal-crew"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-mcp-dark.svg"><img src="assets/badge-mcp-light.svg" alt="Mcp: ON NPM" height="30"></picture></a> <a href="https://bhaweshtibrewal.com/ai-agents/social-content-creator-agent/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-site-dark.svg"><img src="assets/badge-site-light.svg" alt="Website of the crew" height="30"></picture></a>

<h3><a href="#quick-install">Install</a> &nbsp;·&nbsp; <a href="https://github.com/bhaweshtibrewal/ai-agents">The whole AI crew</a></h3>

<p><picture><source media="(max-width: 600px)" srcset="assets/demo-phone.svg"><img src="assets/demo.svg" alt="A captured run of source_check.py on two invented drafts: five made-up things in the first, none in the post from the founder's answers." width="100%"></picture></p>

</div>

**Social Content Creator Agent** is a free, open-source AI agent skill. It asks five questions, writes the post from your answers and names every number, name and quote your notes do not have. It also writes platform-ready social posts from a brief: hooks, LinkedIn posts, X threads, Instagram captions and reshare captions, using only sourced facts. It works in any AI assistant or agent that loads the open Agent Skills format, local agents included (see [Use it with](#use-it-with)). An `AGENTS.md` copy covers other coding agents.

## What it does

<h3>From your answers, not from a template</h3>

<img align="right" src="assets/row-1.svg" alt="From your answers, not from a template: quoted from the worked example" width="470">

The first line is the thing that surprised you, with your own number next to it.

<br clear="all">

<h3>Threads that fit</h3>

<img align="right" src="assets/row-2.svg" alt="Threads that fit: a captured run" width="470">

It counts the way X does, so a link is 23 characters and a post over the limit is caught.

<br clear="all">

<h3>The hook shows before "see more"</h3>

<img align="right" src="assets/row-3.svg" alt='The hook shows before "see more": a captured run' width="470">

It tells you when the first lines of a LinkedIn post run past the cut.

<br clear="all">

**What it won't do:** planning the week, replies or posting (use the [Social Media Manager Agent](https://github.com/bhaweshtibrewal/social-media-manager-agent)) or making the image (use the [Brand Designer Agent](https://github.com/bhaweshtibrewal/brand-designer-agent)).

<details>
<summary><b>Everything it does, in full</b></summary>

### Five questions, then a post only you could write

It interviews you first: five questions, your exact words. It has thirty worked first lines, weak next to strong, sorted by what
you have. Then a script reads the draft against your answers and names what is made up. A captured run on
`examples/interview/` (invented):

```text
$ python3 source_check.py draft-1.txt --notes notes.txt
line 1: number not in your notes: 30
line 1: claim not in your notes: studies show
line 3: number not in your notes: 85
line 5: quote not in your notes: This tool changed my business and my life
line 5: name not in your notes: Dana Ferreira
looked up 3 number(s), 1 name(s), 1 quote(s): 5 thing(s) without a source

$ python3 source_check.py draft-2.txt --notes notes.txt
looked up 9 number(s), 3 name(s), 2 quote(s): 0 thing(s) without a source
```

The agent works like a social content creator. With no brief it asks five questions first (`references/hooks-playbook.md`)
and checks the draft against the answers (`scripts/source_check.py`). It:

1. Reads the brief or the answers and opens every source before writing.
2. Writes five hooks and picks the most specific true one.
3. Writes the main post, then rewrites it for each platform: first comment, X thread, Instagram caption and reshare
   caption.
4. Picks an approved visual template or writes a request for a designer.
5. Re-checks changeable numbers the day before.
6. Runs a self-check (truth, one idea, character counts, alt text, links, banned words) and fills the content tracker row.
7. Covers LinkedIn posts and carousels, X threads, Instagram, Threads, Bluesky, Shorts and TikTok captions. For
   Reddit it writes a fact sheet for a person, never a ready post.
8. Counts characters with `scripts/count_chars.py`: X with URLs as 23, and the LinkedIn hook against the see-more cut.
9. **Short video scripts.** Voiceover scripts for reels and shorts: a first-second hook, one promise, a numbered body, proof on screen, an ending that loops into the start and one call to action, judged on saves and shares.
10. **Punctuation house style.** `count_chars.py` flags em dashes and possible serial commas as warnings. Each rule
   can be switched off per project.

It uses only the brief's facts and never posts. Hook patterns, platform formats, the carousel template, the
self-check and one invented worked example are in `skills/social-content-creator-agent/references/`.

</details>

<details>
<summary><b>Repeat the runs on this page</b></summary>

Every terminal on this page is a captured run of the files in this repo. Nothing in it was edited, long lines are only
wrapped. To repeat them:

```bash
git clone https://github.com/bhaweshtibrewal/social-content-creator-agent
cd social-content-creator-agent/examples
python3 -I ../skills/social-content-creator-agent/scripts/source_check.py interview/draft-1.txt --notes interview/notes.txt
python3 -I ../skills/social-content-creator-agent/scripts/source_check.py interview/draft-2.txt --notes interview/notes.txt
python3 -I ../skills/social-content-creator-agent/scripts/count_chars.py x before/thread.txt
python3 -I ../skills/social-content-creator-agent/scripts/count_chars.py x after/thread.txt
python3 -I ../skills/social-content-creator-agent/scripts/count_chars.py linkedin linkedin.txt
```

</details>

## Quick install

```bash
npx skills add bhaweshtibrewal/social-content-creator-agent
```

It works in any AI assistant or agent that loads the open Agent Skills format. The routes are under [Use it with](#use-it-with). Every install route is under [Install](#install).

## Use it over MCP

Load this agent, or the whole AI crew, into any AI assistant or agent that speaks MCP with the free local MCP server [bhaweshtibrewal-crew](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew).
It runs on your own machine and checks every file against the hub catalogue.

```bash
# this agent only
npx -y bhaweshtibrewal-crew --only social-content-creator-agent
# the whole crew
npx -y bhaweshtibrewal-crew
```

Add the line as an MCP server in your assistant's settings. Setup lines for each kind of client are in the [MCP server README](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew#readme).

<details>
<summary><b>First run, how it works and the rules it follows</b></summary>

## First run

On first use in a project the skill sets itself up. It reads `.crew/profile.md` (shared by every crew member) and
`.crew/social-content-creator-agent.md`, or detects what it can from your project and asks at most 3 short questions with suggested
defaults. It reads your channels, voice guide and recent posts, then asks which house punctuation rules apply and where the LinkedIn cut sits. Skip any question, or say "reconfigure" later. No secrets are stored, only environment
variable names.

## How it works

1. The skill is one folder: `skills/social-content-creator-agent/SKILL.md` plus 6 reference files that load only when a step needs them.
2. The agent loads it when a request matches the skill's description, or when it is asked for by name.
3. It follows the written workflow step by step and asks only for what is missing.
4. The skill is Markdown plus two standard-library scripts (`scripts/count_chars.py`, `scripts/source_check.py`) that only read the files you
   give it. No binary, no background process and no account.

## Rules it follows

From `SKILL.md`, word for word:

- Never invent facts, numbers, quotes or customers. A gap is asked about, never filled.
- A quote is word for word and has that person's yes. So does a name.
- One post, one idea.
- Cut "excited to announce", "game changer", "in today's world", "unpopular opinion" and every "very".
- No em dashes and no comma before the last "and", unless their own guide says so.
- No hashtags unless asked. Then three at most, in CamelCase.
- Every image has alt text. For Reddit write a fact sheet, never a ready post.
- Never post, schedule or message anyone.

</details>

<details>
<summary><b>When to use it and example prompts</b></summary>

## When to use it

The skill loads when a request looks like one of these:

- "Write the LinkedIn post and first comment from this brief."
- "Turn this blog article into an X thread."
- "Write the Instagram caption and request the image."
- "Draft a reshare caption for our founder."
- "Adapt this article as a native LinkedIn article."
- "Re-check the numbers in tomorrow's post."
- "Turn this guide into a LinkedIn carousel."

## Example prompts

```text
Write the LinkedIn post, first comment and a three-post X thread from the brief in social/briefs/export-feature.md.

Turn our article at blog/why-we-rebuilt-search.md into a LinkedIn post that sells the read, plus an Instagram caption.

Here is a draft that failed review twice. Rewrite the hook and keep every fact from the brief.

Turn docs/setup-guide.md into an 8-slide LinkedIn carousel with alt text, then count the X thread with count_chars.py.

Write a 40-second reel script from this brief with a hook, a numbered body and a loop ending.
```

</details>

<details>
<summary><b>Use it with any AI assistant or agent</b></summary>

## Use it with

Social Content Creator Agent is one folder in the open Agent Skills format (`skills/social-content-creator-agent/SKILL.md`), so any AI assistant or agent that loads that format can use it as a skill. This repo's CI checks the format with the Agent Skills validator.

| Where you work | How to add it |
| --- | --- |
| A coding agent that loads skills | Copy `skills/social-content-creator-agent/` into `.agents/skills/` in the project or `~/.agents/skills/` for every project, or into the skills folder your agent's docs name |
| An assistant with a plugin marketplace | `/plugin marketplace add bhaweshtibrewal/ai-agents` then `/plugin install social-content-creator-agent@bhaweshtibrewal` |
| A chat assistant that takes skill uploads | Upload the folder, a `.zip` of it (ready on the [latest release](https://github.com/bhaweshtibrewal/social-content-creator-agent/releases/latest)) or `SKILL.md` as a skill, with code execution on where it asks |
| A chat assistant without skills | Add `SKILL.md` to a project and ask it to follow the file |
| Any assistant that speaks MCP | Add `npx -y bhaweshtibrewal-crew --only social-content-creator-agent` as an MCP server |
| A local agent on a local model | Copy the folder into the agent's skills folder, the same way as a coding agent |
| Any other agent | Point it at `AGENTS.md`, or paste `SKILL.md` into its instructions |

One copy into the shared `.agents/skills/` folder serves every agent that reads it:

```bash
git clone https://github.com/bhaweshtibrewal/social-content-creator-agent
mkdir -p ~/.agents/skills && cp -R social-content-creator-agent/skills/social-content-creator-agent ~/.agents/skills/
```

Helper scripts run only where the agent can run code. Some hosted assistants give them no internet access.

</details>

<details>
<summary><b>FAQ</b></summary>

## FAQ

### What is Social Content Creator Agent?

Social Content Creator Agent is a free, open-source AI agent skill published as part of Bhawesh Tibrewal's AI Crew. It asks five questions, writes the post from your answers and names every number, name and quote your notes do not have. It also writes platform-ready social posts from a brief: hooks, LinkedIn posts, X threads, Instagram captions and reshare captions, using only sourced facts.

### Does Social Content Creator Agent work with my AI assistant?

Yes. Social Content Creator Agent is a skill in the open Agent Skills format, so any AI assistant or agent that loads `SKILL.md` folders can use it: coding agents, chat assistants that take skill uploads and local agents. One that does not load skills can follow `AGENTS.md`. Every route is under [Use it with](#use-it-with).

### Can Social Content Creator Agent run with a local model?

Yes, through any local agent that loads skills. Copy the folder into `~/.agents/skills/` (or the folder that agent's docs name), then start the agent on a local model.

### How is Social Content Creator Agent installed?

Run `npx skills add bhaweshtibrewal/social-content-creator-agent`. The other routes are under [Install](#install): a plugin marketplace, a manual copy or `AGENTS.md`.

### Is Social Content Creator Agent free?

Yes. It is licensed under Apache-2.0, so it can be used, changed and shared, in commercial work too.

</details>

<details>
<summary><b>Every install route</b></summary>

## Install

### 1. From the crew marketplace (all agents)

```text
/plugin marketplace add bhaweshtibrewal/ai-agents
/plugin install social-content-creator-agent@bhaweshtibrewal
```

### 2. From this repo alone

```text
/plugin marketplace add bhaweshtibrewal/social-content-creator-agent
/plugin install social-content-creator-agent@social-content-creator-agent
```

### 3. `npx skills add`

```bash
npx skills add bhaweshtibrewal/social-content-creator-agent
```

### 4. Manual copy

```bash
git clone https://github.com/bhaweshtibrewal/social-content-creator-agent
cp -R social-content-creator-agent/skills/social-content-creator-agent ~/.agents/skills/
```

For one project only, copy into `<project>/.agents/skills/` instead. An agent that reads skills from another folder names it in its docs.

### 5. Any other AI assistant or agent

Copy `skills/social-content-creator-agent/` into `.agents/skills/` (one project) or `~/.agents/skills/` (all projects). The routes are
under [Use it with](#use-it-with). An agent that does not load skills can follow `AGENTS.md`.

Installer commands change between versions. If one fails, check it against your tool's docs.

</details>

<details>
<summary><b>Repo layout and checks</b></summary>

## Repo layout

```text
skills/social-content-creator-agent/SKILL.md          the workflow (Agent Skills format)
skills/social-content-creator-agent/references/   playbooks, templates and checklists the skill loads on demand
skills/social-content-creator-agent/scripts/count_chars.py   X and LinkedIn character checks
skills/social-content-creator-agent/scripts/source_check.py  what the draft says that the notes do not
tests/                            standard-library tests (python3 -I tests/run_all.py)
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
pip install skills-ref && agentskills validate skills/social-content-creator-agent   # the skills-ref package installs agentskills
```

In CI the word list comes from the `CHECK_BANNED_WORDS` repo secret (the words themselves, one per line) and the
allow list from the `CHECK_ALLOW_PATTERNS` repo secret (one pattern per line).

</details>

## Make this agent better

Did it get something wrong? You can help from your browser. No terminal and no setup.

- **Tell us what went wrong:** [open the form](https://github.com/bhaweshtibrewal/social-content-creator-agent/issues/new?template=agent-got-it-wrong.yml&agent=Social%20Content%20Creator%20Agent). It asks three things: what you asked, what came back and what you expected.
- **Fix the words yourself:** [open this agent's text](https://github.com/bhaweshtibrewal/social-content-creator-agent/edit/main/skills/social-content-creator-agent/SKILL.md), change it and press the green button. GitHub makes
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

Social Content Creator Agent, Copyright 2026 Bhawesh Tibrewal.

> **See every agent in Bhawesh Tibrewal's AI Crew:** [the crew hub](https://github.com/bhaweshtibrewal/ai-agents) · [the website with every agent](https://bhaweshtibrewal.com/ai-agents/)
