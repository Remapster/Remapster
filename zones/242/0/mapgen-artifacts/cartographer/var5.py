import sys,re
v=sys.argv[1];t=open('scratch/r1base.svg').read()
g=int(v[1]); T={'M':1188,'N':1184}[v[0]]; xl,xr=1377,1477
def sub(i,a,b):
    global t
    m=re.search(r'<path id="%s" .*?/>'%i,t); s=m.group(0); assert a in s,(i,a,s)
    t=t.replace(s,s.replace(a,b))
Y=T-2
sub('floor-3','1445,1228 L1443,1185',f'{1478+g},1228 L{xr+g},{Y} L1443,{Y}')
sub('wall-tba19b','M1445,1228 L1443,1185',f'M1443,{Y}')
sub('floor-2','L1379,1228 L1368,1171',f'L{1379-g},1228 L{xl-g},{Y} L1368,1171')
if Y!=1185: sub('floor-2','L1432,1150 L1443,1185',f'L1432,1150 L1443,{Y}')
sub('wall-t5bd6c','M1443,1185',f'M1443,{Y}'); sub('wall-t5bd6c','L1379,1228',f'L{xl},{Y}')
W=lambda n,d:f'<path id="wall-{n}" class="rm-s-wall_built" data-layer="walls" d="{d}"/>\n'
new=f'<path id="floor-5" class="rm-f-floor_built" data-layer="context" d="M1381,1228 L{xl+2},{T} L{xr-2},{T} L1476,1228 Z"/>\n'
new+=W(2,f'M1379,1228 L{xl},{Y}')+W(3,f'M1478,1228 L{xr},{Y} L1443,{Y}')
i=t.index('<path id="wall-t76693"'); t=t[:i]+new+t[i:]
t=re.sub(r'<path id="wall-1" .*?/>\n?','',t)
open('out/drawing.svg','w').write(t)
