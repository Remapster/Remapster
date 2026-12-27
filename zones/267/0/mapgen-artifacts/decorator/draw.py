import re
S={'mountain':(120,80,60,78),'hill':(36,34,18,32),'crystal':(20,32,10,30)}
def st(i,k,x,y,s=1,m=0,layer='decorations'):
    w,h,ax,ay=S[k]; t=f' transform="translate({2*x} 0) scale(-1 1)"' if m else ''
    f=lambda v:f'{v:.1f}'.rstrip('0').rstrip('.')
    return f'<use id="{i}" data-layer="{layer}" href="#rm-{k}" x="{f(x-ax*s)}" y="{f(y-ay*s)}" width="{f(w*s)}" height="{f(h*s)}"{t}/>'
M,H='mountain','hill'
C={
'north':('north-cave',[(M,950,565,1.08,0),(M,874,602,1,1),(M,1018,604,1.05,1),(M,800,656,.95,0),(M,922,674,1.08,0),(M,1042,674,1,1)]),
'nw-far':('northwest-field',[(M,560,775,1.08,0),(H,496,822,1.1,0),(M,618,840,1,1)]),
'nw-near':('northwest-field',[(M,695,738,1,1),]),
'north-inner':('north-cave',[(M,908,820,.95,0)]),
'ne':('east-way',[(M,1318,655,1.08,0),(M,1262,728,1,1),(M,1432,762,1.05,0),(H,1386,664,1.1,1)]),
'ne-inner':('homepoint-field',[(H,1204,900,1.1,0),(H,1232,908,1,1)]),
'east':('east-field',[(M,1524,955,1.08,0),(M,1446,1000,.95,1),(M,1586,1012,1,1),(M,1518,1072,.95,0)]),
'west-inner':('west-field',[(H,798,950,1.1,0),(H,828,955,.95,1)]),
'west':('west-field',[(M,530,1062,1.08,0),(M,650,1078,1.05,1),(M,578,1144,1,1),(M,704,1150,1,0)]),
'west-south':('southwest-north-field',[(M,884,1188,.95,1)]),
'southeast':('woh-gates-field',[(M,1436,1172,1.08,0),(M,1372,1236,1,1),(M,1492,1236,1,0)]),
'southeast-near':('woh-gates-field',[(M,1520,1335,1,0)]),
'southwest':('west-end-field',[(M,650,1345,1.05,0),(M,545,1412,1.05,1),(M,645,1444,1,1)]),
'south-west':('southwest-field',[(M,820,1558,1.05,0),(M,908,1592,1,1)]),
'south':('south-field',[(M,1020,1538,1.05,1),(M,1092,1604,.95,0)]),
'south-east':('south-link-field',[(M,1246,1550,1.05,0),(M,1322,1566,.95,1)]),
}
add={}
for n,(a,l) in C.items():
    for i,(k,x,y,s,m) in enumerate(l,1): add.setdefault(a,[]).append(st(f'range.{n}.{i}',k,x,y,s,m))
W=add.setdefault('west-field',[])
W.append('<path id="west-gate" data-layer="landmarks" class="rm-f-paper rm-s-building" d="M789,1025 L798,1025 L798,1047 L789,1047 Z"/>')
W.append('<path id="west-gate.panel" data-layer="landmarks" class="rm-s-building" d="M789,1036 L798,1036"/>')
for i,(x,y) in enumerate([(828,1028),(828,1044),(862,1028),(862,1044)],1):
    W.append(f'<path id="column.{i}" data-layer="landmarks" class="rm-f-paper rm-s-building" d="M{x-2},{y-2} L{x+2},{y-2} L{x+2},{y+2} L{x-2},{y+2} Z"/>')
for i,(x,y,s,m) in enumerate([(1284,944,1,0),(1321,950,1.08,1),(1345,968,.92,0)],1):
    add.setdefault('east-field',[]).append(st(f'ice.{i}','crystal',x,y,s,m,'landmarks'))
t=open('scratch/decor.empty.svg').read()
for a,l in add.items():
    t,n=re.subn(rf'(<g id="{a}" [^>]*>\n)',lambda m:m[1]+'\n'.join(l)+'\n',t); assert n==1,a
open('out/decor.svg','w').write(t)
