# Imported by build_compact.py. condense(text) returns the compact version of one role file.
# It removes whole blocks only (no rewording):
#   - H2 sections: Cross-role patterns, Roles reviewed only once, Unclear
#   - per entry: "Titles merged here", "Named once ..." bullets
#   - per entry: earlier versions inside a multi-item "Changes over time" bullet
#       (whole bullet when the entry has its own "Most recent list" bullet; otherwise all but the last item)
import sys, re, os
FILES = ['roles-software.md', 'roles-data-ai.md', 'roles-it-cloud-security.md', 'roles-product-project.md',
         'roles-business-other.md', 'roles-engineering-science-health.md']
DROP_H2 = ('Cross-role patterns', 'Roles reviewed only once', 'Unclear')
NOTE = ('- Compact edition: each entry keeps the role\'s latest list. Left out here, and kept in the complete edition: '
        'the titles merged into each entry, items he named only once or twice, earlier versions of each list, '
        'patterns across roles, roles he reviewed only once, and unclear points. '
        'A single numbered item under "Changes over time" is the last of a longer list.')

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
        if h2 == 'Contents' and ln.strip() in ('- Cross-role patterns', '- Roles reviewed only once', '- Unclear'):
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
