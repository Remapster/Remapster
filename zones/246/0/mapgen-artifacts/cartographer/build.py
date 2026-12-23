import re, xml.etree.ElementTree as ET
from shapely.geometry import LineString
src=open('drawing.svg').read()
head=src[:src.index('<g id=')]
# traced lines, for the ids
traced={}
for m in re.finditer(r'<path id="(wall-t\w+)"[^>]*? d="([^"]+)"',open('walls.svg').read()):
    pts=[tuple(map(float,p.split(','))) for p in re.findall(r'[-\d.]+,[-\d.]+',m[2])]
    if len(pts)>1: traced[m[1]]=LineString(pts)
areas={}; order=[]
def area(i,name):
    if i not in areas: areas[i]=(name,[]); order.append(i)
def d(p,close=False): return 'M'+' L'.join(f'{round(x)},{round(y)}' for x,y in p)+(' Z' if close else '')
def floor(a,p,layer='floor-L0',holes=(),sub=None):
    s=' '.join([d(p,1)]+[d(h,1) for h in holes])
    areas[a][1].append(('floor',layer,'rm-f-floor_built',s,None,sub,bool(holes)))
def wall(a,p,layer='walls',close=False):
    areas[a][1].append(('wall',layer,'rm-s-wall_built',d(p,close),LineString(list(p)+([p[0]] if close else [])),None,False))
def room(a,p,sub):
    areas[a][1].append(('floor','interiors','rm-s-detail',d(p),None,sub,False))
I=lambda x,y:(x,y)
MX=lambda x,y:(2196-x,y)
MY=lambda x,y:(x,2048-y)
MXY=lambda x,y:(2196-x,2048-y)
T=lambda f,p:[f(*q) for q in p]
# ---- Harbor Bridge
a='harbor-bridge'; area(a,'Harbor Bridge')
floor(a,[(829,986),(1357,986),(1357,1001),(1365,1001),(1365,1014),(1392,1014),(1392,1034),(1365,1034),(1365,1047),(1357,1047),(1357,1072),(1264,1072),(1264,1062),(931,1062),(931,1072),(829,1072),(829,1035),(813,1035),(813,1013),(829,1013)])
area('harbor-bridge-east','Harbor Bridge, towards Sauromugue')
floor('harbor-bridge-east',[(1357,986),(1521,986),(1521,1072),(1357,1072),(1357,1047),(1365,1047),(1365,1034),(1392,1034),(1392,1014),(1365,1014),(1365,1001),(1357,1001)],'context')
wall(a,[(829,986),(948,986)]); wall(a,[(966,986),(1230,986)]); wall(a,[(1248,986),(1357,986)])
wall(a,[(829,1062),(948,1062)]); wall(a,[(966,1062),(1230,1062)]); wall(a,[(1248,1062),(1357,1062)])
wall(a,[(931,1062),(931,1072),(829,1072),(829,1062)]); wall(a,[(1264,1062),(1264,1072),(1357,1072)])
for f in (I,MY):
    wall(a,T(f,[(829,986),(829,1013)]))
    wall(a,T(f,[(867,986),(867,1003),(839,1003),(839,1013)]))
    wall(a,T(f,[(1357,986),(1357,1001),(1365,1001),(1365,1014),(1392,1014)]))
# the two stairwells in the bridge
for f in (I,MXY):
    wall(a,T(f,[(1118,990),(1050,990),(1045,993),(1043,997),(1045,1002),(1050,1005),(1118,1005)]))
# ---- the storey under the bridge
a='under-bridge'; area(a,'Passage under the bridge')
P=[(1033,1008),(1136,1008),(1136,998),(1163,998),(1163,1040),(1059,1040),(1059,1050),(1033,1050)]
floor(a,P); floor(a,P,'floor-L1')
h='walls-hidden'
wall(a,[(1050,1008),(1033,1008),(1033,1017)],h)
wall(a,[(1069,1008),(1136,1008),(1136,998),(1163,998),(1163,1005)],h)
wall(a,[(1033,1050),(1059,1050),(1059,1040),(1126,1040)],h)
wall(a,[(1146,1040),(1163,1040)],h)
area('room-468','Room 468'); area('room-469','Room 469')
room('room-468',[(1163,1007),(1163,1005),(1177,1005),(1177,988),(1274,988),(1274,1002),(1248,1002),(1248,1050),(1163,1050),(1163,1015)],468)
room('room-469',[(1033,1041),(1033,1057),(991,1057),(991,1017),(1033,1017),(1033,1033)],469)
# ---- halls with their stairs, NW as the pattern
for a,n,f in (('hall-sandoria','Air Travel Agency, north-west',I),('hall-kazham','Air Travel Agency, north-east',MX),('hall-bastok','Air Travel Agency, south-west',MY),('hall-windurst','Air Travel Agency, south-east',MXY)):
    area(a,n)
    floor(a,T(f,[(948,902),(1042,902),(1042,986),(948,986)]))
    wall(a,T(f,[(948,986),(948,902)])); wall(a,T(f,[(1042,986),(1042,902)]))
    wall(a,T(f,[(948,961),(1008,961)]))
    wall(a,T(f,[(948,941),(955,941)])); wall(a,T(f,[(970,941),(1042,941)]))
# ---- docks and terminal rooms, San d'Oria as the pattern
out_w=[(962,794),(941,779),(922,759),(915,736),(911,708)]
out_e=[(1028,794),(1050,779),(1069,759),(1076,736),(1080,708)]
quay=[(935,670),(935,720),(938,737),(945,752),(954,761),(966,769),(979,773),(1004,773)]
in_e=[(1014,789),(1026,786),(1037,781),(1047,774),(1055,765),(1063,755),(1068,744),(1072,722)]
for a,n,rw,re_,dx,rot in (('dock-sandoria',"San d'Oria dock",470,495,0,0),('dock-kazham','Kazham dock',473,498,205,0),('dock-bastok','Bastok dock',471,496,0,1),('dock-windurst','Windurst dock',472,497,205,1)):
    f=(lambda x,y,dx=dx:(1990-x+dx,2048-y)) if rot else (lambda x,y,dx=dx:(x+dx,y))
    area(a,n)
    floor(a,T(f,[(911,524),(918,524),(918,592),(935,592),(935,629),(948,636),(948,663)]+quay+[(1004,789)]+in_e+[(1072,524),(1080,524)]+out_e[::-1]+[(999,796),(999,800),(1027,800),(1027,819),(1024,819),(1024,839),(1016,839),(1016,819),(974,819),(974,839),(966,839),(966,819),(963,819),(963,800),(991,800),(991,796)]+out_w))
    # west side: neck, corridor, gate, foot of the dock wall, quay as far as the gangway
    wall(a,T(f,[(966,839),(966,819),(963,819),(963,800),(991,800),(991,796)]+out_w+[(911,524),(918,524),(918,592),(935,592),(935,629),(948,636)]))
    wall(a,T(f,[(948,663)]+quay+[(1004,796)]))
    wall(a,T(f,[(1024,839),(1024,819),(1027,819),(1027,800),(999,800),(999,796),(1004,796)]+out_e+[(1080,524),(1072,524)]+in_e[::-1]+[(1004,789)]))
    wall(a,T(f,[(974,839),(974,819),(1016,819),(1016,839)]))
    wall(a,T(f,[(918,694),(919,732),(923,744),(928,755),(935,765),(944,774),(954,781),(965,786),(976,790),(987,791),(987,796)]))
    # rooms: rw is the one at the pattern's west (turned round in the south)
    w,e=f'room-{rw}',f'room-{re_}'
    area(w,f'Room {rw}'); area(e,f'Room {re_}')
    floor(w,T(f,[(945,839),(995,839),(995,902),(945,902)]),sub=rw)
    floor(e,T(f,[(995,839),(1045,839),(1045,902),(995,902)]),sub=re_)
    wall(w,T(f,[(966,839),(945,839),(945,902),(966,902)]))
    wall(w,T(f,[(974,902),(1016,902)])); wall(w,T(f,[(974,839),(1016,839)]))
    wall(w,T(f,[(995,839),(995,902)]))
    wall(e,T(f,[(1024,839),(1045,839),(1045,902),(1024,902)]))
# ---- tower and west ways
a='tower'; area(a,'Tower at the west end')
court=[(782,1012),(790,1012),(793,1015),(793,1033),(790,1036),(782,1036)]
floor(a,[(711,998),(763,998),(774,986),(798,986),(813,1000),(813,1048),(798,1062),(774,1062),(763,1050),(711,1050)],holes=[court])
wall(a,court,close=True)
for f in (I,MY):
    wall(a,T(f,[(659,1012),(711,1012),(711,998),(727,998)]))
    wall(a,T(f,[(746,998),(763,998),(774,986),(798,986),(813,1000),(813,1013),(839,1013)]))
    wall(a,T(f,[(763,998),(763,1012)]))
a='residential-bridge'; area(a,'Bridge to the Residential Area')
floor(a,[(584,1006),(659,1006),(659,1012),(711,1012),(711,1036),(659,1036),(659,1042),(584,1042)])
wall(a,[(584,1006),(659,1006),(659,1012)]); wall(a,[(584,1042),(659,1042),(659,1036)])
W=[(727,998),(725,960),(720,926),(714,900),(707,878),(690,836),(678,812),(652,774)]
E=[(746,998),(744,960),(739,927),(733,898),(724,870),(713,842),(701,815),(686,788),(669,761)]
a='qufim-way'; area(a,'Way to Qufim Island')
floor(a,W+[(634,749),(692,708),(699,716),(705,711),(707,703),(720,706),(716,713),(704,723),(710,732)]+E[::-1])
wall(a,W+[(634,749),(692,708),(698,716),(705,711),(707,703)])
wall(a,E+[(710,732),(704,723),(716,713),(720,706)])
floor(a,[(707,703),(709,697),(709,686),(721,686),(721,699),(720,706)],'context')
a='lower-jeuno-way'; area(a,'Way to Lower Jeuno')
floor(a,[(727,1050),(746,1050),(744,1088),(743,1097),(724,1097),(725,1088)])
wall(a,[(727,1050),(725,1088),(724,1097)]); wall(a,[(746,1050),(744,1088),(743,1097)])
floor(a,[(724,1097)]+T(MY,W[2:])+[(669,1287)]+T(MY,E[2:-1])[::-1]+[(743,1097)],'context')
# ---- ids: the traced line a wall runs along most
cand=[]
for ai in order:
    for k,it in enumerate(areas[ai][1]):
        if it[0]=='wall':
            b=it[4].buffer(3.5)
            for t,l in traced.items():
                o=l.intersection(b).length
                if o>6 and o>.4*l.length: cand.append((o,ai,k,t))
ids={};used=set()
for o,ai,k,t in sorted(cand,reverse=True):
    if (ai,k) not in ids and t not in used: ids[ai,k]=t; used.add(t)
n={'wall':0,'floor':0}; out=[head]
for ai in order:
    out.append(f'<g id="{ai}" data-name="{areas[ai][0]}">\n')
    for k,(kind,layer,cls,s,_,sub,hole) in enumerate(areas[ai][1]):
        i=ids.get((ai,k))
        if not i: n[kind]+=1; i=f'{kind}-{n[kind]}'
        out.append(f'<path id="{i}" class="{cls}" data-layer="{layer}"'+(f' data-sub-area="{sub}"' if sub else '')+(' fill-rule="evenodd"' if hole else '')+f' d="{s}"/>\n')
    out.append('</g>\n')
out.append('</svg>\n')
open('out/drawing.svg','w').write(''.join(out))
print(n,len(used))
