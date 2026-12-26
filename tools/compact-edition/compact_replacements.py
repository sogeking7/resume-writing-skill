# Exact text replacements applied after the blocks are removed. Each must match exactly once.
GUIDE = {
    '02-format-and-layout.md': [
        ('8. Differences by role, seniority and country\n9. Said once or rarely\n10. Points the source leaves unclear\n11. Checklist',
         '8. Differences by role, seniority and country\n9. Points the source leaves unclear\n10. Checklist'),
        ('## 10. Points the source leaves unclear', '## 9. Points the source leaves unclear'),
        ('## 11. Checklist', '## 10. Checklist'),
    ],
    '03-header-location-work-authorization.md': [
        ('- By role and country\n- Said once or rarely\n- Not clear in the notes\n', '- By role and country\n- Not clear in the notes\n'),
    ],
    '04-summary-and-skills-sections.md': [
        ('- Directors and above\n- Summary: said once or rarely\n', '- Directors and above\n'),
        ('- What goes at the top instead\n- Skills: said once or rarely\n', '- What goes at the top instead\n'),
        ('unusually hot job markets (see the rare points below).', 'unusually hot job markets (a rare point, described in the complete edition).'),
    ],
    '06-keywords-tailoring-job-titles.md': [
        ('- 8. Job titles and entries\n- 9. Said once or rarely\n', '- 8. Job titles and entries\n'),
    ],
    '09-job-search-strategy.md': [
        (' It also has a short part on writing job postings.', ''),
        ('9. The market\n10. Differences by field and country\n11. For employers: writing a job posting\n12. Checklist',
         '9. Differences by field and country\n10. Checklist'),
        ('## 10. Differences by field and country', '## 9. Differences by field and country'),
        ('## 12. Checklist', '## 10. Checklist'),
        ('use parts 3 and 10 first', 'use parts 3 and 9 first'),
    ],
    '08-special-situations.md': [
        ('for one of the short explanations in parts 2, 7, 12 and 14)',
         'for one of the short explanations in parts 7 and 12, or one of the three lines that `04-summary-and-skills-sections.md` allows)'),
    ],
    'review-method.md': [
        ('Sources: the casebook of his reviews from 17 August to 25 December 2026 (`more/casebook-2026-aug-oct.md`, `more/casebook-2026-oct-dec.md`, sections 3 and 4), the numbers chapter (`full/12-numbers.md`, groups 1.1 to 1.3, 1.13, 1.14, 1.17 to 1.19 and 1.47) and the rare points on his reviews in `full/01-mindset-and-hiring-process.md`.',
         'Sources: the casebook of his reviews from 17 August to 25 December 2026, the numbers chapter, and the rare points on his reviews in the chapter on mindset and the hiring process. These are in the complete edition of the skill, not in this one.'),
        (' Use `09-job-search-strategy.md`, parts 2 to 4, and `17-numbers-cheat-sheet.md`.', ' Use `09-job-search-strategy.md`, parts 2 to 4.'),
        ('uses his own slang for passing or rejecting a resume (`more/glossary.md`).', 'uses his own slang for passing or rejecting a resume.'),
    ],
}
ROLES = {
    'roles-engineering-science-health.md': [
        (' A shorter list for PLC engineers is under "Roles reviewed only once" in roles-software.md.', ''),
    ],
    'roles-it-cloud-security.md': [
        ('(standard from August 2026; see changes).', '(standard from August 2026).'),
    ],
    'roles-software.md': [
        (' (Compare the blockchain engineer entry under "Roles reviewed only once".)', ''),
        ('His accuracy estimates by country are under "Cross-role patterns".', 'His accuracy estimates by country are in the complete edition.'),
        ('- The Salesforce administrator is a different role: see "Roles reviewed only once".', '- The Salesforce administrator is a different role; this edition has no entry for it.'),
    ],
}
