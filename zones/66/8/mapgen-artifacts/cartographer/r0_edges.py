"""Close each log bridge towards the hall, take the floor out of the mound, dash three gates."""
import re, sys
cls = sys.argv[1]
s = open('drawing.svg').read()
n, out, L = 133, [], s.split('\n')
i = 0
while i < len(L):
    out.append(L[i])
    if re.search(r'id="floor-\d+" class="rm-f-floor_built" data-layer="floor-L1"', L[i]):
        a, b = L[i+1], L[i+2]
        assert 'walls-hidden' in a and 'walls-hidden' in b
        out += [a, b]; i += 2
        p, q = (re.search(r' d="M(\d+,\d+)', x)[1] for x in (a, b))
        n += 1
        out.append(f'<path id="ledge-{n}" class="{cls}" data-layer="walls" d="M{p} L{q}"/>')
    i += 1
s = '\n'.join(out)
assert n == 165, n
mound = re.search(r'id="ledge-27"[^>]* d="([^"]+)"', s)[1]
s, k = re.subn(r'(id="floor-1" [^>]* d="[^"]+)"', lambda m: m[1] + ' ' + mound + '"', s); assert k == 1
for f in (3, 6, 7):
    s, k = re.subn(rf'(id="floor-{f}" [^>]*data-covered=)"no"', r'\1"yes"', s); assert k == 1
open('out/drawing.svg', 'w').write(s)
