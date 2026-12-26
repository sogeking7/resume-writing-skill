# Imported by build_compact.py. condense(text) returns the compact version of one role file.
# It removes whole blocks only (no rewording):
#   - H2 sections: Contents, Cross-role patterns, Roles reviewed only once, Unclear
#   - per entry: "Titles merged here", "Named once ..." bullets
#   - per entry: earlier versions inside a multi-item "Changes over time" bullet
#       (whole bullet when the entry has its own "Most recent list" bullet; otherwise all but the last item)
#   - per entry: one-line "Level differences he states: none" and "Changes over time: none visible" bullets
#   - per entry: the sub-bullets of a "Published list" bullet (older and country rows of his spreadsheet), and the
#       whole bullet when the published row repeats a list already in the entry ("the same ...", "the items above ...")
#       or is a remark about the sheet ("the sheet ...")
#   - the header bullet that explains "Published list" (SKILL.md explains it)
import sys, re, os
FILES = ['roles-software.md', 'roles-data-ai.md', 'roles-it-cloud-security.md', 'roles-product-project.md',
         'roles-business-other.md', 'roles-engineering-science-health.md']
DROP_H2 = ('Contents', 'Cross-role patterns', 'Roles reviewed only once', 'Unclear')
NOTE = ('- Compact edition: each entry keeps the role\'s latest list. '
        'A single sub-item under "Changes over time" is the last of a longer list.')

PUB_NOTE_START = '- "Published list" lines give the row for that job title in his public spreadsheet'
EMPTY_LINES = ('- Level differences he states: none', '- Level differences he states: none explicit',
               '- Changes over time: none visible')
PUB = '- **Published list**'
PUB_DROP = ('the same', 'the items above', 'the sheet')

def pub_text(line):
    """Text of a Published-list bullet after its label and the "(row ...)" part."""
    body = line[len(PUB):]
    if body.startswith(':'): return body[1:].strip()
    k = body.find('): ')
    return body[k + 3:].strip() if k >= 0 else body.strip()

def label_of(line):
    m = re.match(r'- (?:\*\*)?([^:*]{2,80}?)(?:\*\*)?:', line)
    return m.group(1).strip() if m else ''

def split_blocks(body):
    """body: list of lines of one entry (after the ### line). Returns list of blocks (each a list of lines)."""
    blocks = []; cur = None
    for ln in body:
        if ln.startswith('- '):
            cur = [ln]; blocks.append(cur)
        elif cur is not None and (ln.startswith('  ') or ln.strip() == ''):
            cur.append(ln)
        else:
            cur = [ln]; blocks.append(cur)   # stray line: keep as its own block
            cur = None
    return blocks

def condense_entry(name, body, log):
    blocks = split_blocks(body)
    labels = [label_of(b[0]) if b and b[0].startswith('- ') else '' for b in blocks]
    has_recent = any(l.startswith('Most recent list') for l in labels)
    out = []
    for b, lab in zip(blocks, labels):
        if lab.startswith('Titles merged') or lab.startswith('Named once'):
            continue
        solid = [x for x in b if x.strip()]
        if len(solid) == 1 and solid[0].rstrip().rstrip('.') in EMPTY_LINES:
            continue
        if b[0].startswith(PUB):
            if pub_text(b[0]).startswith(PUB_DROP):
                log.append(('PUB-DROPPED', name, 0, '')); continue
            out.append([b[0]] + ([''] if b[-1].strip() == '' else []))
            continue
        if lab.startswith('Changes over time'):
            idx = [i for i, ln in enumerate(b) if re.match(r'  (\d+\.|-) ', ln)]
            if len(idx) >= 2:
                if has_recent:
                    log.append(('DROPPED-ALL', name, len(idx), ''))
                    continue
                tail = b[idx[-1]:]
                while tail and tail[-1].strip() == '': tail.pop()
                kept = [b[0]] + tail
                log.append(('KEPT-LAST', name, len(idx), '\n'.join(tail)))
                out.append(kept + [''] if b[-1].strip() == '' else kept)
                continue
        out.append(b)
    return [ln for b in out for ln in b]


def condense(text):
    lines = text.split('\n')
    out = []; log = []
    i = 0; h2 = None; skipping = False; note_done = False
    while i < len(lines):
        ln = lines[i]
        if ln.startswith('## '):
            h2 = ln[3:].strip()
            skipping = h2.startswith(DROP_H2)
            if not note_done:
                while out and out[-1].strip() == '': out.pop()
                out.append(NOTE); out.append(''); note_done = True
            if not skipping: out.append(ln)
            i += 1; continue
        if skipping:
            i += 1; continue
        if h2 is None and ln.startswith(PUB_NOTE_START):
            i += 1; continue
        if ln.startswith('### '):
            j = i + 1; body = []
            while j < len(lines) and not lines[j].startswith('#'):
                body.append(lines[j]); j += 1
            out.append(ln)
            out.extend(condense_entry(ln[4:], body, log))
            i = j; continue
        out.append(ln); i += 1
    text = '\n'.join(out)
    return re.sub(r'\n{3,}', '\n\n', text).rstrip('\n') + '\n'
