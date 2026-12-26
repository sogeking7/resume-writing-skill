# Resume-writing skill and notes on the Headless Headhunter channel

Unofficial notes on every public video of the YouTube channel [Headless Headhunter](https://www.youtube.com/@headlessheadhunter), in which a recruiter reviews viewers' resumes, and a resume-writing skill for Claude built from those notes.

This repository is not affiliated with the channel and is not endorsed by it. The method belongs to the channel's author. The notes paraphrase what he says and give the video and the minute for each statement, so every point can be checked against the original.

## Contents

| Path | What it is |
|---|---|
| [`plugins/resume-writing/`](plugins/resume-writing/) | The skill as a Claude plugin, compact edition: [`SKILL.md`](plugins/resume-writing/skills/resume-writing/SKILL.md) and 15 reference files, under 500 KiB of text |
| [`plugins/resume-writing-complete/`](plugins/resume-writing-complete/) | The same skill, complete edition: [`SKILL.md`](plugins/resume-writing-complete/skills/resume-writing/SKILL.md) and 36 reference files, about 1.9 MB of text |
| [`.claude-plugin/marketplace.json`](.claude-plugin/marketplace.json) | The catalog file that lets Claude install either plugin straight from this repository |
| [`resume-writing.skill`](resume-writing.skill) | The complete edition packaged as one file, for installing without a plugin |
| [`headless-headhunter-notes/`](headless-headhunter-notes/) | The notes library: a notes file for each of 801 videos, 32 topic chapters, notes on the four documents he publishes on his site, and an index. Start with its [README](headless-headhunter-notes/README.md) |
| [`headless-headhunter-notes.zip`](headless-headhunter-notes.zip) | The same notes library as one download |
| [`tools/compact-edition/`](tools/compact-edition/) | The scripts that build the compact edition from the complete one |

## The skill

The skill tells Claude how to write, rewrite and review a resume with this recruiter's method, how to choose the requirements for a job title, and how to diagnose a job search that gets no interviews. It comes in two editions.

**Compact edition** (`resume-writing`):

- `SKILL.md`: the method on one page as it stood in December 2026, and the steps for each kind of request.
- 8 topic guides and a review method, without the points he made only once or rarely.
- 6 files with the latest requirement list he gives for each of more than 100 job titles.

**Complete edition** (`resume-writing-complete`) adds:

- 3 more guides (the hiring process; interviews, salary, AI tools and scams; every figure he gives) and the rare points in all guides.
- The earlier versions of each role's list, every row of his published spreadsheet of requirement lists (the compact edition keeps only the rows that add something), the roles he reviewed only once, and the rules that apply only to particular kinds of role.
- 11 full topic chapters, a glossary, a list of points he made rarely, two casebooks of recent reviews, and a comparison of his written guide, template and example resume with the videos.

The compact edition exists because the plugin directory accepts at most 500 KiB of text from publishers that are not verified organisations. It is built from the complete edition by the scripts in [`tools/compact-edition/`](tools/compact-edition/), which remove whole files and whole blocks. Apart from pointers to the removed parts, nothing in it is reworded.

## Install

This repository is a plugin marketplace named `resume-writing-skill`. It holds two plugins, `resume-writing` and `resume-writing-complete`. Install one of them, not both: they answer the same requests.

**Claude Code in a terminal.** Type this in a session. It adds the marketplace and installs the plugin in one step:

```text
/plugin install resume-writing --marketplace sogeking7/resume-writing-skill
```

For the complete edition:

```text
/plugin install resume-writing-complete --marketplace sogeking7/resume-writing-skill
```

The same from a shell, without starting a session:

```bash
claude plugin install resume-writing --marketplace sogeking7/resume-writing-skill
```

**Claude apps (claude.ai, the desktop app, Cowork).** Open the plugins page at [claude.ai/customize/plugins](https://claude.ai/customize/plugins), or select **Plugins** in the sidebar. Select **Add**, then **Add marketplace**, and enter `sogeking7/resume-writing-skill`. Then select a plugin in the list and add it. A plugin added this way belongs to your Claude account, so it is also available in Claude Code the next time you start a session signed in to the same account.

**Use it.** Ask for help with a resume and Claude loads the skill by itself, or type `/resume-writing:resume-writing` followed by your request (`/resume-writing-complete:resume-writing` for the complete edition).

**Get later changes.** In Claude Code, run `claude plugin update resume-writing@resume-writing-skill` in a shell, or open `/plugin`, go to the Marketplaces tab and update `resume-writing-skill`. In the Claude apps, select **Check for updates** for the marketplace on the plugins page. The compact plugin carries a version number and updates when that number changes; the complete plugin has none and follows this repository's commits.

**Without a plugin.**

- Claude Code: copy the folder `plugins/resume-writing-complete/skills/resume-writing` (or the compact one, `plugins/resume-writing/skills/resume-writing`) into `~/.claude/skills/`. The skill is then `/resume-writing`.
- Claude apps: upload `resume-writing.skill` where you manage skills, if your plan or organisation allows custom skills.

## Coverage

- 801 videos, which is every public video that had content on 26 December 2026: 611 long videos and 190 shorts, 293 hours in all, published from 27 June 2024 to 25 December 2026.
- Not covered: about 147 members-only videos, and 3 live streams that had not aired.

## How it was made

The notes and the skill were written with Claude, an AI assistant, from the videos' automatic captions. Each notes file was checked against the transcript of its video, and every reference in the topic chapters was checked by program against the video's id, date and length. On 26 December 2026 the notes were also compared with the guide, template, example resume and spreadsheet that the author publishes on his site; where they differ from the videos, both versions are given with their dates. The details are in the [notes library README](headless-headhunter-notes/README.md).

## Limits

- The captions are automatic, so some names of tools and companies may be garbled. The notes can contain errors; the video is the source.
- His advice changed over two and a half years. The notes keep the older versions and mark the most recent one.
- The advice is about the United States job market.
- This is one recruiter's method. The notes report it; they do not test it.
- The names, phone numbers and addresses in the skill's example resumes are invented.

To report an error, open an issue.

## Licence

[MIT](LICENSE). The licence covers the text of the notes and of the skill in this repository. It gives no rights in the channel's videos, which belong to their author.
