import re
o=[]
def st(name,ls):
    for i,(a,b,c,d) in enumerate(ls,1): o.append(f'<path id="stair-{name}-{i}" class="rm-s-stair" data-layer="stairs" d="M{a},{b} L{c},{d}"/>')
st('n',[(963,617,989,617),(963,612,989,612),(974,607,989,607),(977,602,989,602)])
st('ne',[(1347,y,1373,y) for y in range(620,579,-5)])
st('w',[(x,1063,x,1089) for x in range(648,607,-5)])
st('s',[(x,1319,x,1345) for x in range(1161,1120,-5)])
st('se',[(1434,1319,1434,1345),(1439,1319,1439,1345),(1444,1319,1444,1335),(1449,1319,1449,1332)])
n=0
for xs,rows in (((880,912,944),((807,-1),(833,1))),((1136,1168,1200),((1191,-1),(1217,1)))):
    for y,s in rows:
        for x in xs:
            n+=1
            o.append(f'<path id="claw-{n}" class="rm-s-building" data-layer="landmarks" d="M{x-5},{y} L{x-9},{y+12*s} L{x},{y+25*s} L{x+9},{y+12*s} L{x+5},{y}"/>')
for i,(x,y,k,m) in enumerate([(752,737,.9,0),(745,791,1,1),(1266,988,.95,1),(1350,1000,.9,0),(1040,1252,1.1,0),(1092,1296,.9,1),(1050,1321,.95,0)],1):
    t=f' transform="translate({2*x} 0) scale(-1 1)"' if m else ''
    o.append(f'<use id="tree-{i}" data-layer="decorations" href="#rm-tree" x="{x-22*k:g}" y="{y-50*k:g}" width="{44*k:g}" height="{52*k:g}"{t}/>')
p='out/decor.svg'; t=open(p).read()
t=re.sub(r'(<g id="platforms"[^>]*>\n).*?(</g>)',lambda m:m[1]+'\n'.join(o)+'\n'+m[2],t,flags=re.S)
open(p,'w').write(t)
