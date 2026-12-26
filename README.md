# Resume-writing skill and notes on the Headless Headhunter channel

Unofficial notes on every public video of the YouTube channel [Headless Headhunter](https://www.youtube.com/@headlessheadhunter), in which a recruiter reviews viewers' resumes, and a resume-writing skill for Claude built from those notes.

This repository is not affiliated with the channel and is not endorsed by it. The method belongs to the channel's author. The notes paraphrase what he says and give the video and the minute for each statement, so every point can be checked against the original.

## Contents

| Path | What it is |
|---|---|
| [`resume-writing/`](resume-writing/) | The skill: [`SKILL.md`](resume-writing/SKILL.md) and 35 reference files |
| [`resume-writing.skill`](resume-writing.skill) | The same skill packaged as one file for installing |
| [`headless-headhunter-notes/`](headless-headhunter-notes/) | The notes library: a notes file for each of 801 videos, 32 topic chapters and an index. Start with its [README](headless-headhunter-notes/README.md) |
| [`headless-headhunter-notes.zip`](headless-headhunter-notes.zip) | The same notes library as one download |

## The skill

The skill tells Claude how to write, rewrite and review a resume with this recruiter's method, how to choose the requirements for a job title, and how to diagnose a job search that gets no interviews. It holds:

- `SKILL.md`: the method on one page as it stood in December 2026, and the steps for each kind of request.
- 11 topic guides and a review method.
- 7 files with the requirements he gives for more than 100 job titles.
- 11 full topic chapters, a glossary, a list of points he made rarely, and two casebooks of recent reviews.

To install it:

- Claude Code: copy the `resume-writing` folder into `~/.claude/skills/`.
- Claude apps: upload `resume-writing.skill` where you manage skills, if your plan or organisation allows custom skills.

## Coverage

- 801 videos, which is every public video that had content on 26 December 2026: 611 long videos and 190 shorts, 293 hours in all, published from 27 June 2024 to 25 December 2026.
- Not covered: about 147 members-only videos, and 3 live streams that had not aired.

## How it was made

The notes and the skill were written with Claude, an AI assistant, from the videos' automatic captions. Each notes file was checked against the transcript of its video, and every reference in the topic chapters was checked by program against the video's id, date and length. The details are in the [notes library README](headless-headhunter-notes/README.md).

## Limits

- The captions are automatic, so some names of tools and companies may be garbled. The notes can contain errors; the video is the source.
- His advice changed over two and a half years. The notes keep the older versions and mark the most recent one.
- The advice is about the United States job market.
- This is one recruiter's method. The notes report it; they do not test it.
- The names, phone numbers and addresses in the skill's example resumes are invented.

To report an error, open an issue.
