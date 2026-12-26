# usage: make_compact_skill_md.py <complete SKILL.md> <out SKILL.md>
# Derives the compact edition's SKILL.md from the complete one with exact replacements (each must match once).
import sys
src, dst = sys.argv[1], sys.argv[2]
t = open(src, encoding='utf-8').read()
R = []
def rep(old, new): R.append((old, new))

rep('using the complete method of the recruiter behind', 'using the method of the recruiter behind')

rep('Use it to write and review resumes his way, and to answer questions about what he says.\n',
    'Use it to write and review resumes his way, and to answer questions about what he says.\n\n'
    'This is the compact edition of the skill. It holds the method, eight topic guides, the review method and the latest requirement list for each job title. What it leaves out is listed under "Not in this edition" at the end.\n')

rep('If the role is in none of the role files, say that neither his reviews nor his published list cover it, and build the list from postings.',
    'If the role is not in these files, say that this edition has no list for it (roles he reviewed only once are left out) and build the list from postings.')

rep('Use `references/17-numbers-cheat-sheet.md` for the yardstick of each group.',
    'Use part 4 of the same file for the yardstick of each group.')

rep('If the topic is not in the files, say that the notes do not cover it. `references/more/glossary.md` explains his expressions.',
    'If the topic is not in these files, say that this compact edition does not cover it, and do not answer for him from memory. It leaves out interviews, salary, paid services and scams, the detail of how recruiters and hiring managers work, and the points he made only once or rarely.')

rep('| `references/09-job-search-strategy.md` | Ratios, how many applications, when and where to apply, networking, cover letters, LinkedIn, the market |\n'
    '| `references/10-interviews-salary-ai-scams.md` | Using AI to write a resume, showing AI experience, ATS claims, paid services and scams, interviews, salary |\n'
    '| `references/01-hiring-process-and-mindset.md` | How recruiters and hiring managers read, what an ATS does, the attitude he teaches |\n'
    '| `references/17-numbers-cheat-sheet.md` | Any figure he gives: ratios, seconds, counts, percentages, dates, with their versions over time |\n',
    '| `references/09-job-search-strategy.md` | Ratios and the yardstick for each group, how many applications, when and where to apply, networking, cover letters, LinkedIn, differences by field and country |\n')

rep('**Topic guides** (condensed and checked against the chapters; each ends with a checklist)',
    '**Topic guides** (condensed and checked against the full chapters; the points he made only once or rarely are left out)')

rep('**Role requirements** (`references/roles/`; what he says each job title needs, with the list as it changed; the note under the table says which list to use)',
    '**Role requirements** (`references/roles/`; what he says each job title needs; the note under the table says which list to use)')

rep('| `role-specific-rules.md` | Rules that apply only to particular kinds of role |\n', '')

rep('Each role file opens with a list of the roles it contains and ends with the roles he reviewed only once and, in three files, the job titles that appear only in his published list. If a role is not there, search the other role files before saying he did not cover it.',
    'If a role is not in the file that the table names, search the other role files before saying that this edition has no list for it. A title he never reviewed can still be under "Titles only in his published list" at the end of a role file.')

rep('; `references/more/published-documents.md` lists each difference.', '; the complete edition lists each difference.')

old_tail_start = '**Full chapters and other material** (open only when a guide does not answer the question, or the user wants the evidence or the history)'
old_tail_end = 'The separate notes library made with this skill has the video and the minute for every statement.\n'
a = t.index(old_tail_start); b = t.index(old_tail_end) + len(old_tail_end)
assert t.count(old_tail_start) == 1 and t.count(old_tail_end) == 1
new_tail = (
    'In the guides and role files, a date in parentheses such as "(Jun 2026)" is the month of the video in which he said it. '
    'A tag such as `[R12]`, `[02:R12]`, `[S2 Gaps]` or `[Section 4, By field]` is the number of a rule or section in the full chapter that the guide was made from, not a part of the guide itself. The full chapters are not in this edition, so a tag is only a pointer for someone who has the complete edition.\n'
    '\n'
    '## Not in this edition\n'
    '\n'
    'This compact edition is sized for the plugin directory. The complete edition also has:\n'
    '\n'
    '- the full chapter behind each guide, with how often he said each thing and the points he made only once or rarely;\n'
    '- guides on the hiring process and on interviews, salary, AI tools and scams, and a list of every figure he gives;\n'
    '- in the role files: the list of roles in each file, merged titles, items named once or twice, the earlier versions of each list, patterns across roles, unclear points, the roles he reviewed only once, and the rows of his published sheet that repeat a list or hold an older or country version;\n'
    '- the rules that apply only to particular kinds of role;\n'
    '- a glossary of his expressions, two casebooks of his reviews from August to December 2026, and a comparison of his written guide, template and example resume with the videos.\n'
    '\n'
    'It is in the project\'s repository, https://github.com/sogeking7/resume-writing-skill, with notes on every video. When a question needs something that is not here, say so and name the repository. Do not fetch it yourself unless the user asks.\n'
)
t = t[:a] + new_tail + t[b:]

for old, new in R:
    n = t.count(old)
    if n != 1: raise SystemExit('matched %d times: %r' % (n, old[:80]))
    t = t.replace(old, new)
open(dst, 'w', encoding='utf-8').write(t)
print('compact SKILL.md: %d bytes, %d lines' % (len(t.encode()), t.count('\n')))
