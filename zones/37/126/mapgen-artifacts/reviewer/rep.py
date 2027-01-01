p='out/report.md'; s=open(p).read()
i=s.index('## Routes'); s=s[i:]
s='''# Review r0 of the regeneration run, map 37/126 (Temenos)

The remark shut-gates is followed: both side gates of the central hall are shut, its south doors stay open. No new finding. F002 (ledge ends, low, for compose) stays open.

'''+s
def r(a,b):
    global s
    assert a in s,a
    s=s.replace(a,b)
lines=s.split('\n'); out=[]
for l in lines:
    if l.startswith('- Central hall to the north hall by the west'):
        l='- West gate of the central hall, F-8: shut, reads as plain wall from both sides. Central hall to the north hall now goes by G-9, G-10, F-10, E-10, E-9, E-8, E-7, E-6, F-6, G-6, G-5: clear; the ramps read as gaps between two ledges.'
    elif l.startswith('- Central hall to the north hall by the east'):
        l='- East gate, J-8: shut, the same. The way goes by I-9, I-10, J-10, K-10, K-9, K-8, K-7, K-6, J-6, I-6, I-5: clear, mirror of the west.'
    out.append(l)
s='\n'.join(out)
r(' Walked again in r1:',' As before:'); r('the same, walked again in r1.','the same.')
r('none left without a line since r1','none without a line')
r('the eight small islands','the large island is the whole map, which has no exit (no-exits); the eight small ones')
open(p,'w').write(s)
