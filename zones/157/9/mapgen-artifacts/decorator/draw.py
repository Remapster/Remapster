import math,re
p='out/decor.svg'; s=open(p).read()
s=re.sub(r'(<g id="[^"]+" data-name="[^"]+">).*?(</g>)',r'\1\n\2',s,flags=re.S)
def put(area,x):
    global s
    s,n=re.subn(r'(<g id="%s" [^>]*>\n)'%area,lambda m:m[1]+x+'\n',s); assert n==1
c=1024
# one eighth of the outline, corner by corner, then mirrored round the tower
f=[(-238,-436)]
P=lambda x,y:f'{c+x},{c+y}'
tl=lambda m:[m(*q) for q in [(-313,-378),(-322,-420),(-280,-445),(-238,-436)]]
d=f'M{P(-238,-436)} A343,343 0 0 1 {P(238,-436)}'
lobe=[(280,-445),(322,-420),(313,-378),(327,-371),(337,-354),(337,-337),(354,-337),(371,-327),(378,-313),(420,-322),(445,-280),(436,-238)]
rot=lambda q,k:q if k==0 else rot((-q[1],q[0]),k-1)
for k in range(4):
    if k: d+=f' A343,343 0 0 1 {P(*rot((238,-436),k))}'
    pts=[P(*rot(q,k)) for q in lobe]
    for i in range(0,12,3): d+=' C'+' '.join(pts[i:i+3])
d+=' Z'
put('hall',f'<path id="tower.outline" class="rm-s-decoration" data-layer="decorations" data-unreached="1" d="{d}"/>')
put('basin','<path id="water.basin" class="rm-f-water" data-layer="water" d="M1131,1112 L1145,1122 L1174,1145 L1173,1160 L1160,1173 L1145,1174 L1122,1145 L1112,1131 L1111,1124 L1116,1116 L1124,1111 Z"/>')
def fan(name,cx,cy,a0):
    out=[]
    for i,a in enumerate(range(a0,a0+161,8)):
        q=[(cx+r*math.cos(math.radians(a)),cy+r*math.sin(math.radians(a))) for r in (18,55)]
        out.append(f'<path id="{name}-{i+1}" class="rm-s-stair" data-layer="stairs" d="M{q[0][0]:.1f},{q[0][1]:.1f} L{q[1][0]:.1f},{q[1][1]:.1f}"/>')
    return '\n'.join(out)
put('northeast-stairs',fan('stairs.ne',1216,832,90))
put('southeast-stairs',fan('stairs.se',1216,1216,90))
put('southwest-stairs',fan('stairs.sw',832,1216,0))
nw=[f'<path id="stairs.pad-{i+1}" class="rm-s-stair" data-layer="stairs" d="M{t+3},{t-3} L{t-3},{t+3}"/>' for i,t in enumerate((831,828,825,822))]
put('northwest-chamber','\n'.join(nw))
open(p,'w').write(s)
