# usage: build_compact.py <complete skill dir> <compact SKILL.md or "-"> <out skill dir>
# The out dir is deleted and written again.
# Builds the compact edition of the skill from the complete one by removing whole blocks only:
#   guides : every "Said once or rarely" block (H2 section, H3 subsection or bold-led block), plus listed H2 sections
#   roles  : see condense_roles_lib.py (imported)
# Then applies a short list of exact text replacements for cross-references to parts that are not shipped.
import sys, re, os, shutil, importlib.util
full, skill_md, out = sys.argv[1], sys.argv[2], sys.argv[3]
here = os.path.dirname(os.path.abspath(__file__))

GUIDES = ['02-format-and-layout.md', '03-header-location-work-authorization.md', '04-summary-and-skills-sections.md',
          '05-bullets.md', '06-keywords-tailoring-job-titles.md', '07-education-certifications-projects-new-grads.md',
          '08-special-situations.md', '09-job-search-strategy.md', 'review-method.md']
# extra H2 sections dropped whole (exact heading text)
DROP_H2 = {
    '09-job-search-strategy.md': ['## 9. The market', '## 11. For employers: writing a job posting'],
}
RARE = re.compile(r'said once or rarely', re.I)
NOTE = ('Compact edition: the points he made only once or rarely are left out of this file. '
        'They are in the complete edition of the skill.')

def strip_rare(lines, extra_h2):
    out = []; i = 0; removed = []
    while i < len(lines):
        ln = lines[i]; kind = None
        if ln.startswith('## ') and (RARE.search(ln) or ln.strip() in extra_h2): kind = 'H2'
        elif ln.startswith('### ') and RARE.search(ln): kind = 'H3'
        elif re.match(r'\*\*Said once or rarely', ln): kind = 'BOLD'
        if kind:
            j = i + 1
            while j < len(lines):
                l2 = lines[j]
                if kind == 'H2' and l2.startswith('## '): break
                if kind == 'H3' and (l2.startswith('## ') or l2.startswith('### ')): break
                if kind == 'BOLD' and l2.startswith('#'): break
                j += 1
            removed.append((kind, ln.strip()[:70], sum(len((l + '\n').encode()) for l in lines[i:j])))
            i = j; continue
        out.append(ln); i += 1
    return out, removed

def apply_replacements(name, text, pairs):
    for old, new in pairs:
        n = text.count(old)
        if n != 1:
            raise SystemExit('REPLACEMENT in %s matched %d times (expected 1): %r' % (name, n, old[:90]))
        text = text.replace(old, new)
    return text

spec = importlib.util.spec_from_file_location('repl', os.path.join(here, 'compact_replacements.py'))
repl = importlib.util.module_from_spec(spec); spec.loader.exec_module(repl)

if os.path.isdir(out): shutil.rmtree(out)
os.makedirs(os.path.join(out, 'references', 'roles'))
total = 0
for g in GUIDES:
    text = open(os.path.join(full, 'references', g), encoding='utf-8').read()
    lines, removed = strip_rare(text.split('\n'), DROP_H2.get(g, []))
    text = '\n'.join(lines)
    # the copy of the source chapter is not shipped
    text, n = re.subn(r' \(a copy is in `full/[^`]+`\)', ' (in the complete edition of the skill, not in this one)', text)
    # note at the end of the preamble, before the contents list
    if removed and any(k != 'H2' or RARE.search(t) for k, t, b in removed):
        assert text.count('\n## Contents\n') == 1, g
        text = text.replace('\n## Contents\n', '\n' + NOTE + '\n\n## Contents\n')
    text = apply_replacements(g, text, repl.GUIDE.get(g, []))
    text = re.sub(r'\n{3,}', '\n\n', text).rstrip('\n') + '\n'
    open(os.path.join(out, 'references', g), 'w', encoding='utf-8').write(text)
    b = len(text.encode()); total += b
    print('%-56s %6d bytes  (-%d in %d blocks; source-line fix x%d)' % (g, b, sum(r[2] for r in removed), len(removed), n))

# roles
spec2 = importlib.util.spec_from_file_location('cr', os.path.join(here, 'condense_roles_lib.py'))
cr = importlib.util.module_from_spec(spec2); spec2.loader.exec_module(cr)
for f in cr.FILES:
    text = cr.condense(open(os.path.join(full, 'references', 'roles', f), encoding='utf-8').read())
    text = apply_replacements(f, text, repl.ROLES.get(f, []))
    open(os.path.join(out, 'references', 'roles', f), 'w', encoding='utf-8').write(text)
    b = len(text.encode()); total += b
    print('%-56s %6d bytes' % ('roles/' + f, b))

src_md = skill_md if skill_md != '-' else os.path.join(full, 'SKILL.md')
shutil.copyfile(src_md, os.path.join(out, 'SKILL.md'))
b = os.path.getsize(os.path.join(out, 'SKILL.md')); total += b
print('%-56s %6d bytes%s' % ('SKILL.md', b, '   (PLACEHOLDER: complete edition SKILL.md)' if skill_md == '-' else ''))
print('TOTAL skill: %d bytes = %.1f KiB' % (total, total / 1024.0))
