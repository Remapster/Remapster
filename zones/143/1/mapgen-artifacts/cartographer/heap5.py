import re,json
p='out/drawing.svg'; s=open(p).read()
def path(i): return re.search(r'<path[^>]*id="%s"[^>]* d="([^"]+)"'%i,s).group(1)
E=['980,1062','977,1060','976,1056','977,1053','981,1050']      # east end, south to north
W=['961,1051','965,1053','966,1056','965,1059','961,1061']      # west end, north to south
pts=lambda d:re.findall(r'-?\d+,-?\d+',d)
P=lambda a,z='':'M'+' L'.join(a)+z
fd=path('floor-1'); rings=[pts(r) for r in fd.split('Z') if r.strip()]
outer=rings[0]; k=next(i for i,r in enumerate(rings) if '972,1052' in r); hole=rings.pop(k)
a,b=outer.index('986,1065'),outer.index('947,1061'); assert outer[a+1:b]==['971,1060','967,1062']
h=hole.index('972,1052'); assert hole[h-1]=='986,1049' and hole[h+1]=='949,1050'
around=(hole[h+1:]+hole[:h])[::-1]
assert around[0]=='986,1049' and around[-1]=='949,1050'
rings[0]=outer[:a+1]+E+around+W+outer[b:]
s=s.replace(fd,' '.join(P(r,' Z') for r in rings))
o=path('wall-t1c20a'); q=pts(o); w1=path('wall-1'); r=pts(w1)
j=q.index('987,1100'); c=r.index('972,1052')
s=s.replace('d="%s"'%o,'d="%s"'%P(q[:j+1]))
east=r[:c]+E[::-1]+['986,1065','987,1100']
west=r[c+1:][::-1]+W+q[q.index('947,1061'):]
s=s.replace('d="%s"/>'%w1,'d="%s"/>\n<path id="wall-6" class="rm-s-wall" data-layer="walls" d="%s"/>'%(P(east),P(west)))
open(p,'w').write(s)
f='out/handoff.json'; H=[x for x in json.load(open(f)) if x['id']!='heap-open']
for x in H:
    if x['id']=='heaps-closed':
        x['text']="Five tunnels end on each side of a heap of rock: at (928,972), (968,992), (992,907), (1148,992) and (972,1056). The floor between the two ends is left out. The game map closes the first four and leaves a gap at the fifth; that one is closed on purpose, by the remark heap-fifth-closed: a tester found it shut from both sides in the game. This replaces the handoffs pinches-open and heap-open. The surveyor's notes pinches-open and narrow-ways say the data has floor through them; that floor is the ground under the rock. From the exit, the way to the water hall is now round over G-8 and H-7."
        x['applies_to']={'box':[916,896,1160,1072]}
json.dump(H,open(f,'w'),indent=1)
