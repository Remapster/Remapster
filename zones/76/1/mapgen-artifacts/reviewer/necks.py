"""List every doorway: pairs of parallel jambs, their width and middle, in a drawing.
usage: necks.py drawing.svg"""
import re, sys
t = open(sys.argv[1]).read()
segs = []
ends = {}
for m in re.finditer(r'<path\b[^>]*>', t):
    s = m.group(0)
    if 'data-layer="walls"' not in s:
        continue
    i = re.search(r'\bid="([^"]+)"', s).group(1)
    p = [tuple(map(float, x.split(','))) for x in re.findall(r'[-\d.]+,[-\d.]+', re.search(r'\bd="([^"]+)"', s).group(1))]
    for q in (p[0], p[-1]):
        ends.setdefault(q, []).append(i)
    if len(p) == 2:
        a, b = sorted(p)
        L = abs(a[0]-b[0]) + abs(a[1]-b[1])
        if L < 12:
            segs.append((i, a, b))
used = set()
n = 0
for k, (i, a, b) in enumerate(segs):
    for j, c, d in segs[k+1:]:
        for ax in (0, 1):
            o = 1-ax
            if a[ax] == b[ax] and c[ax] == d[ax] and a[o] == c[o] and b[o] == d[o] and abs(a[ax]-c[ax]) < 16:
                n += 1
                used |= {i, j}
                mid = (a[ax]+c[ax])/2, (a[o]+b[o])/2
                if ax: mid = mid[::-1]
                print(n, i, j, 'width', abs(a[ax]-c[ax]), 'deep', b[o]-a[o], 'middle', mid)
print('single short segments', [s[0] for s in segs if s[0] not in used])
print('ends met by one wall only', {k: v for k, v in ends.items() if len(v) == 1})
