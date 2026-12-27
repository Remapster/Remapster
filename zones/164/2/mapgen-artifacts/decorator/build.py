# writes the decor groups' content; run again after a change
import re
S={}
def st(g,name,axis,a,b,c0,c1,n=None):
    n=n or max(2,round((b-a)/5)+1)
    for i in range(n):
        t=round(a+(b-a)*i/(n-1))
        d=f"M{t},{c0} L{t},{c1}" if axis=='x' else f"M{c0},{t} L{c1},{t}"
        S.setdefault(g,[]).append(f'<path id="stair-{name}-{i+1}" data-layer="stairs" class="rm-s-stair" d="{d}"/>')
N='north-corridors'
st(N,'north-west','x',1040,1076,730,742)
st(N,'north-east','x',1160,1176,730,742)
st(N,'exit-upper','y',655,690,1178,1190)
st(N,'exit-lower','y',712,728,1178,1190)
st(N,'long-upper','y',782,817,1114,1126)
st(N,'long-lower','y',840,856,1114,1126)
st(N,'low-west','x',1128,1144,858,870)
st(N,'hall-way','x',1192,1208,794,806)
st(N,'rise-south','y',808,824,1178,1190)
st(N,'cave-upper','y',903,919,1178,1190)
st(N,'cave-lower','x',1160,1177,922,934)
C='northwest-cells'
st(C,'cells-east','x',1031,1047,794,806)
st(C,'cells-down','y',808,824,1050,1062)
st('central-halls','halls-down','y',1038,1073,1050,1062)
st('south-cells','cells-up','y',1160,1177,1114,1126)
st('south-cells','cells-west','x',1096,1112,1178,1190)
def pil(g,pts):
    for i,(x,y) in enumerate(pts,1):
        S.setdefault(g,[]).append(f'<path id="pillar-{g}-{i}" data-layer="decorations" class="rm-f-ink_deco" d="M{x-2},{y-2} L{x+2},{y-2} L{x+2},{y+2} L{x-2},{y+2} Z"/>')
pil('north-hall',[(920,850),(936,850),(920,866),(936,866)])
pil('south-hall',[(920,1118),(936,1118),(920,1134),(936,1134)])
pil('east-hall',[(1246,792),(1262,792),(1246,808),(1262,808)])
import os
if os.path.exists('scratch/ladder.txt'): S['caves']=[open('scratch/ladder.txt').read().strip()]
s=open('out/decor.svg').read()
for g,l in S.items():
    s,k=re.subn(rf'(<g id="{g}"[^>]*>\n).*?(</g>)',lambda m:m[1]+'\n'.join(l)+'\n'+m[2],s,flags=re.S); assert k==1
open('out/decor.svg','w').write(s)
