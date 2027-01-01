p='scratch/ponds.py';s=open(p).read()
s=s.replace("# shore lines;","""def R(l,closed=False):
    o=[] if closed else [l[0]]
    n=len(l)
    for i in range(n if closed else n-1):
        a,b=l[i],l[(i+1)%n]
        if closed or i>0: o.append((round(.75*a[0]+.25*b[0]),round(.75*a[1]+.25*b[1])))
        if closed or i<n-2: o.append((round(.25*a[0]+.75*b[0]),round(.25*a[1]+.75*b[1])))
    if not closed:o.append(l[-1])
    return [q for i,q in enumerate(o) if i==0 or q!=o[i-1]]
# shore lines;""",1)
s=s.replace("wallE=P(","N_top,N_east,N_south=map(R,(N_top,N_east,N_south))\nwallE=P(",1)
s=s.replace("new={};","""for p in ponds.values():
    if 'ring' not in p: p['lines']=[R(l) for l in p['lines']]
    p['isl']=[R(i,True) for i in p['isl']]
new={};""",1)
open(p,'w').write(s)
import json
p='out/handoff.json';h=json.load(open(p))
h=[e for e in h if e['id']!='dark-beds-are-floor']
t=open('out/drawing.svg').read()
