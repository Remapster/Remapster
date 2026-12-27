"""Builds out/decor.svg from the empty groups: water (hand outline minus the drawn floor and pillars), pillars, steps."""
import re, subprocess
from shapely.geometry import Polygon, MultiPolygon
from shapely.ops import unary_union
S='drawing.svg'; t=open(S).read()
def polys(d):
    r=[]
    for sub in re.findall(r'M[^M]+',d):
        p=[tuple(map(float,q)) for q in re.findall(r'(-?[\d.]+),(-?[\d.]+)',sub)]
        if len(p)>2: r.append(Polygon(p).buffer(0))
    return r
def xor(ps):
    g=Polygon()
    for p in ps: g=g.symmetric_difference(p)
    return g
el={m[1]:m[0] for m in re.finditer(r'<path id="([^"]+)"[^>]*>',t)}
d=lambda i: re.search(r' d="([^"]+)"',el[i])[1]
floor=unary_union([xor(polys(d(i))) for i in el if i.startswith('floor-') and 'floor-L1' not in el[i]])
pillars=unary_union([p for i in ('wall-29','wall-36','wall-12','wall-27') if i in('wall-29','wall-36') for p in polys(d(i))])
p65=Polygon([(1056,1204),(1057,1207),(1067,1207),(1075,1199),(1074,1192),(1066,1188),(1057,1190),(1054,1201)])
P4=[(1119,1210),(1126,1207),(1135,1208),(1140,1215),(1141,1222),(1136,1229),(1128,1231),(1120,1226),(1116,1219)]
P5=[(1187,1222),(1190,1218),(1199,1217),(1205,1221),(1206,1229),(1200,1235),(1191,1234),(1186,1229)]
# the sea: from the coast out to the frame's edge; its inlet runs under the banks and bridges
sea=Polygon([(870,1190),(1010,1190),(1040,1200),(1070,1175),(1060,1100),(1085,1062),(1110,1062),(1112,1120),(1364,1120),(1408,1120),
             (1560,1131),(1720,1122),(1880,1130),(2048,1124),(2048,2048),(1120,2048),(1128,1880),(1118,1700),(1127,1560),(1125,1472),(1120,1300),(1090,1245),(1010,1240),(870,1245)])
north=Polygon([(1068,960),(1064,947),(1059,936),(1056,926),(1062,916),(1064,905),(1069,896),(1077,890),(1082,880),(1089,872),(1095,880),(1107,885),(1111,898),(1113,908),(1122,909),(1125,915),(1125,920),(1120,923),(1118,929),(1121,935),(1112,970),(1088,985),(1072,975)])
pools=unary_union([Polygon([(1064,1018),(1094,1018),(1094,1046),(1064,1046)]),Polygon([(1084,1002),(1112,1002),(1112,1030),(1084,1030)])])
def out(g,keep=None):
    g=g.difference(floor.buffer(-1.5,join_style=2)).difference(pillars.buffer(3,join_style=2).intersection(floor.union(pillars)).union(pillars)).difference(p65)
    gs=[x for x in getattr(g,'geoms',[g]) if x.area>6 and x.geom_type=='Polygon' and (keep is None or keep(x))]
    s=''
    for x in gs:
        for r in [x.exterior,*x.interiors]:
            c=[]
            for a,b in list(r.coords)[:-1]:
                q=(round(a),round(b))
                if not c or c[-1]!=q: c.append(q)
            if len(c)>2: s+='M'+' L'.join(f'{a},{b}' for a,b in c)+' Z '
        print(round(x.area),[round(v) for v in x.bounds])
    return s.strip()
add={}
print('sea');  add['beach']=[f'<path id="water.sea" class="rm-f-water" data-layer="water" fill-rule="evenodd" d="{out(sea,lambda x:x.area>5000)}"/>',
 f'<path id="water.pools-south" class="rm-f-pond" data-layer="water" fill-rule="evenodd" d="{out(sea,lambda x:x.area<=5000)}"/>']
print('north');add['beach'].append(f'<path id="water.inlet-north" class="rm-f-water" data-layer="water" fill-rule="evenodd" d="{out(north)}"/>')
print('pools');add['beach'].append(f'<path id="water.pools" class="rm-f-pond" data-layer="water" fill-rule="evenodd" d="{out(pools)}"/>')
add['beach'].append('<path id="shore.inlet-north" class="rm-s-decoration" data-layer="water" d="M1063,945 L1059,936 L1056,926 L1062,916 L1064,905 L1069,896 L1077,890 L1082,880 L1089,872 L1095,880 L1106,885"/>')
cl=lambda p:'M'+' L'.join(f'{a},{b}' for a,b in p)+' Z'
R1=[(1076,897),(1078,893),(1085,892),(1088,895),(1089,900),(1085,904),(1080,904),(1076,901)]
R2=[(1068,945),(1070,939),(1073,934),(1078,934),(1082,937),(1087,941),(1088,947),(1086,953),(1082,958),(1076,959),(1073,957),(1069,951)]
add['beach']+=[f'<path id="rock.inlet-{n}" class="rm-f-paper rm-s-building" data-layer="landmarks" data-unreached="1" d="{cl(p)}"/>' for n,p in(('north',R1),('south',R2))]
# one-way drops: where the arrow crosses the ledge, and its turn
for a,x,y,t in (('bank-north',1054,1014,82),('bank-east',1124,1032,263),('bank-south-west',951,1180,7),('bank-south',1021,1253,-6)):
    add[a]=[f'<use id="drop.{a}" data-layer="decorations" href="#rm-one-way" x="{x-44}" y="{y-21}" width="112" height="40" transform="rotate({t} {x} {y})"/>']
add['islands']=[f'<path id="pillar.{n}" class="rm-f-paper rm-s-building" data-layer="landmarks" data-unreached="1" d="{cl(p)}"/>' for n,p in(('west',P4),('island',P5))]
add['store']=[f'<path id="stairs.store-{i}" class="rm-s-stair" data-layer="stairs" d="M929,{y} L935,{y}"/>' for i,y in enumerate((1449,1453,1457),1)]
o=open('decor.svg').read()
h,b=o.split('</defs>',1)
o=h+'</defs>'+re.sub(r'<(?:path|use)\b[^>]*/>\n?','',b)  # empty groups
for k,v in add.items():
    o=re.sub(rf'(<g id="{k}"[^>]*>\n)',lambda m:m[1]+'\n'.join(v)+'\n',o)
open('out/decor.svg','w').write(o)
