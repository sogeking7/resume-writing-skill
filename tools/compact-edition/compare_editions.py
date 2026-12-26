# usage: compare_editions.py <complete skill dir> <compact skill dir>
# Shows every line of the compact edition that is not, character for character, a line of the same file in the complete edition.
import sys, os
full, comp = sys.argv[1], sys.argv[2]
new_total = 0
for d, _, fs in os.walk(comp):
    for f in sorted(fs):
        p = os.path.join(d, f); rel = os.path.relpath(p, comp)
        q = os.path.join(full, rel)
        if not os.path.exists(q): print('ONLY IN COMPACT:', rel); continue
        a = set(open(q, encoding='utf-8').read().split('\n'))
        new = [(i, l) for i, l in enumerate(open(p, encoding='utf-8').read().split('\n'), 1) if l not in a]
        new_total += len(new)
        print('%-62s lines not in the complete file: %d' % (rel, len(new)))
        for i, l in new: print('      %4d: %s' % (i, l[:200]))
print('total changed or added lines: %d' % new_total)
