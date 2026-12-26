# How the compact edition is built

The compact plugin in `plugins/resume-writing/` is generated from the complete one in `plugins/resume-writing-complete/`. Do not edit the compact skill's files by hand: change the complete edition, then run the two commands below from the root of the repository. They need Python 3 and nothing else.

```bash
python3 tools/compact-edition/make_compact_skill_md.py plugins/resume-writing-complete/skills/resume-writing/SKILL.md /tmp/compact-SKILL.md
```

```bash
python3 tools/compact-edition/build_compact.py plugins/resume-writing-complete/skills/resume-writing /tmp/compact-SKILL.md plugins/resume-writing/skills/resume-writing
```

The second command deletes `plugins/resume-writing/skills/resume-writing` and writes it again, then prints the size of each file and the total. The plugin directory accepts at most 500 KiB (512,000 bytes) of text in the whole plugin folder, so keep the total a few kilobytes below that.

What the scripts do:

- `build_compact.py` copies nine guides without their "Said once or rarely" blocks and without two sections of the job-search guide, and applies the exact text replacements listed in `compact_replacements.py`. These replacements fix pointers to parts that are not in the compact edition. A replacement that does not match exactly once stops the build.
- `condense_roles_lib.py` shortens the six role files. It drops the list of roles at the top of each file, the sections on patterns across roles, roles reviewed only once and unclear points, the merged titles and the items named only once or twice in each entry, the earlier versions of each list, and one-line bullets that only say "none". Of the "Published list" lines (the rows of the author's spreadsheet), it keeps the first line when that line gives a list, and drops lines that only say the row repeats a list, that the sheet has no such row, or that the row is given in another file, together with the indented lines for older and country rows. The section "Titles only in his published list" is kept whole.
- `make_compact_skill_md.py` derives the compact `SKILL.md` from the complete one with exact replacements.
- `compare_editions.py` lists every line of the compact edition that is not a line of the same file in the complete edition, to check that nothing else changed:

```bash
python3 tools/compact-edition/compare_editions.py plugins/resume-writing-complete/skills/resume-writing plugins/resume-writing/skills/resume-writing
```

After a rebuild, raise `version` in `plugins/resume-writing/.claude-plugin/plugin.json`. Installed copies of the compact plugin update only when that number changes.
