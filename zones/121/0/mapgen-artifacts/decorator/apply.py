import sys;sys.path.insert(0,'scratch')
import re,cry
from geo import *
trees.update({'tree-11':(1352,1222,.83,True),'tree-12':(1273,1301,.83,False),'tree-15':(1008,1412,.87,True),'tree-16':(1063,1410,.83,False),'tree-17':(1136,1401,.85,False)})
s=open('out/decor.svg').read()
for k,(x,y,K,m) in trees.items():
    if k not in('tree-11','tree-12','tree-15','tree-16','tree-17'): continue
    n=f'<use id="{k}" data-layer="decorations" href="#rm-tree-giant" x="{x-29.8*K:.1f}" y="{y-119*K:.1f}" width="{54*K:.1f}" height="{121*K:.1f}"'+(f' transform="translate({2*x} 0) scale(-1 1)"' if m else '')+'/>'
    s,c=re.subn(rf'<use id="{k}"[^>]*/>',n,s); assert c==1
s=re.sub(r'<use id="crystal-\d+"[^>]*/>\n?','',s); s=re.sub(r'<(path|line) id="boyahda-north-[^>]*/>\n?','',s)
def add(g,t):
    global s
    i=s.index(f'<g id="{g}"'); j=s.index('</g>',i); s=s[:j]+t+'\n'+s[j:]
grp=['north-arm']*2+['west-woods']*4+['outpost-woods']*3+['northeast-glades']*2+['east-woods']*3+['south-woods','southeast-glades']
for (i,c,b),g in zip(cry.place(trees,[]),grp):
    if not b: print('no place',i,c);continue
    _,x,y,h,w,d=b; K=h/43  # blades fill about 41 of 45: keep the visible height near h
    add(g,f'<use id="crystal-{i}" data-layer="decorations" href="#rm-crystal-cluster" x="{x-10*K:.1f}" y="{y-22.5*K:.1f}" width="{20*K:.1f}" height="{45*K:.1f}"/>')
add('southeast-glades','<path id="boyahda-north-line" data-layer="decorations" class="rm-s-leader" d="M1294 1448L1294 1400"/>\n<path id="boyahda-north-head" data-layer="decorations" class="rm-f-label" d="M1294 1392L1299 1406L1289 1406Z"/>')
open('out/decor.svg','w').write(s)
