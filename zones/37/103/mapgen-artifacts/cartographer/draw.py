import re,json
F='out/drawing.svg'
s=open(F).read()
s=s[:s.index('</defs>')+7]
R=lambda x,y,dx:(x+dx,y)
def P(pts,dx,close=False): return 'M'+' L'.join(f'{x+dx},{y}' for x,y in pts)+(' Z' if close else '')
def mir(pts,c=864): return [(2*c-x,y) for x,y in pts][::-1]
def hall(dx,n,ids):
    c='rm-s-wall_built';o=[]
    L=[(864-32,728),(832,764),(821,776),(821,800),(832,812),(832,836),(827,847),(816,852),(794,852),(780,841),(756,841),(742,852),(708,852)]
    B=[(708,916),(720,916),(731,921),(736,932),(736,980),(768,1013),(830,1013),(830,1044)]
    left=L+B; right=mir(left)
    o.append(f'<path id="floor-hall-{n}" class="rm-f-floor_built" data-layer="floor-L0" d="{P(left+right,dx,True)}"/>')
    w=lambda i,p:o.append(f'<path id="{i}" class="{c}" data-layer="walls" d="{P(p,dx)}"/>')
    G=(708,852);H=(1020,852)
    if n=='west':
        w(ids[0],[(864,728)]+L+B[:-1]+[(830,1044),(852,1044)])
        w(ids[1],[(864,728)]+mir(L)[::-1])
        w(ids[2],mir(B)[::-1]+[(876,1044)])
    else:
        w(ids[0],[(864,728)]+L)
        w(ids[1],B+[(852,1044)])
        w(ids[2],[(864,728)]+mir(L)[::-1]+mir(B)[::-1]+[(876,1044)])
    w(ids[3],[(832,914),(832,998),(817,1013)])
    w(ids[4],mir([(832,914),(832,998),(817,1013)])[::-1])
    return o
def lift(dx,n,ids):
    o=[];b='rm-s-wall_built'
    add=lambda i,k,l,d,x='':o.append(f'<path id="{i}" class="{k}" data-layer="{l}"{x} d="{d}"/>')
    fl=lambda i,p:add(f'floor-{i}-{n}','rm-f-floor_built','floor-L0',P(p,dx,True))
    nw=[(830,1044),(830,1161),(812,1161),(796,1190),(820,1204),(830,1187),(846,1174)]
    W=[(790,1200),(774,1228),(797,1268),(821,1254),(806,1228),(814,1214)]
    SW=[(827,1264),(803,1278),(826,1318),(858,1318),(858,1291),(842,1291)]
    fl('corridor',nw+mir(nw)); fl('foot-w',W); fl('foot-e',mir(W)); fl('foot-sw',SW); fl('foot-se',mir(SW))
    X=lambda x:x+dx
    add(f'floor-lift-{n}','rm-f-floor_built','floor-L1',f'M{X(846)},1159 L{X(846)},1210 A32,32 0 1 0 {X(882)},1210 L{X(882)},1159 Z')
    add(ids[0],b,'walls',P(nw[:5],dx))
    add(ids[1],b,'walls',P(mir(nw[:5])[::-1],dx))
    u=' data-unreached="1"'
    for i,p in (('w',W[5:]+W[:4]),('sw',SW[:5])):
        add(f'wall-foot-{i}-{n}',b,'walls',P(p,dx),u)
        add(f'wall-foot-{i.replace("w","e")}-{n}',b,'walls',P(mir(p),dx),u)
    pit=lambda i,d:add(f'ledge-pit-{i}-{n}',b,'walls',d,' data-pit="1"')
    pit('nw',f'M{X(846)},1174 L{X(830)},1187 L{X(820)},1204 L{X(840)},1215 L{X(846)},1210 Z')
    pit('ne',f'M{X(882)},1174 L{X(898)},1187 L{X(908)},1204 L{X(888)},1215 L{X(882)},1210 Z')
    pit('w',f'M{X(814)},1214 L{X(834)},1225 A32,32 0 0 0 {X(858)},1267 L{X(858)},1291 L{X(842)},1291 L{X(806)},1228 Z')
    pit('e',f'M{X(914)},1214 L{X(894)},1225 A32,32 0 0 1 {X(870)},1267 L{X(870)},1291 L{X(886)},1291 L{X(922)},1228 Z')
    for i,x in(('w',846),('e',882)): add(f'ledge-rail-{i}-{n}',b,'walls',P([(x,1140),(x,1174)],dx))
    # ring edge where the three beams meet the platform
    add(f'ledge-ring-nw-{n}',b,'walls',P([(840,1215),(834,1225)],dx))
    add(f'ledge-ring-ne-{n}',b,'walls',P([(888,1215),(894,1225)],dx))
    add(f'ledge-ring-s-{n}',b,'walls',P([(858,1267),(870,1267)],dx))
    add(f'ledge-under-{n}',b,'walls-hidden',P([(846,1174),(882,1174)],dx))
    return o
def g(i,n,o): return f'<g id="{i}" data-name="{n}">\n'+'\n'.join(o)+'\n</g>\n'
wh=hall(0,'west',['wall-t79c91','wall-td8347','wall-t6da59','ledge-ramp-w-west','ledge-ramp-e-west'])
eh=hall(320,'east',['wall-t2dcbd','wall-t8310b','wall-tf436c','ledge-ramp-w-east','ledge-ramp-e-east'])
b='rm-s-wall_built'
wh+=[f'<path id="wall-between-n" class="{b}" data-layer="walls" d="M1024,852 L1024,872"/>',f'<path id="wall-between-s" class="{b}" data-layer="walls" d="M1024,896 L1024,916"/>',
]
s+='\n'+g('hall-west','West hall',wh)+g('hall-east','East hall',eh)+g('lift-west','West corridor and lift',lift(0,'west',['wall-td3478','wall-corridor-e-west']))+g('lift-east','East corridor and lift',lift(320,'east',['wall-t7f84c','wall-corridor-e-east']))+'</svg>\n'
for a in ('852','916'):
    s=s.replace(f'1020,{a}',f'1024,{a}').replace(f'1028,{a}',f'1024,{a}')
cnt={}
names={}
def ren(m):
    i=m.group(1)
    if i.startswith('wall-t') : return m.group(0)
    k=i.split('-')[0]; cnt[k]=cnt.get(k,0)+1; names[i]=f'{k}-{cnt[k]}'
    return f'<path id="{k}-{cnt[k]}"'
s=re.sub(r'<path id="([^"]+)"',ren,s)
json.dump(names,open('scratch/names.json','w'),indent=0)
open(F,'w').write(s)
