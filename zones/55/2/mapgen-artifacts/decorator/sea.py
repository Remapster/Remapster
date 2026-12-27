import re,sys
from shapely.geometry import Polygon,box,MultiPolygon
from shapely.ops import unary_union
svg=open('drawing.svg').read()
d={m[1]:m[2] for m in re.finditer(r'<path id="([^"]+)"[^>]*? d="([^"]+)"',svg)}
def pts(i): return [tuple(map(float,p.split(','))) for p in re.findall(r'-?[\d.]+,-?[\d.]+',re.split(r' ?Z',d[i])[0])]
land=[Polygon(pts(f'floor-{k}')) for k in range(1,24)]
NW=[(1108,569),(1096,573),(1080,575),(1072,592),(1068,608),(1062,622),(1069,632),(1070,646),(1040,650),(985,650),(930,690),(900,740),(843,750),(843,762),(832,765),(826,769),(819,770),(814,764),(813,758),(817,751),(812,744),(815,737),(807,736),(799,739),(788,735),(781,738),(782,743),(778,746),(768,745),(757,752),(745,763),(737,764)]
NW+=eval(open('scratch/nw.txt').read())
SW=[(1039,1224),(1036,1213),(1034,1204),(1027,1197),(1018,1196)]
SW+=eval(open('scratch/sw.txt').read())
SW+=[(1240,1440),(1200,1440),(1185,1400),(1185,1340),(1120,1310),(1112,1250),(1060,1240)]
rock=[(952,714),(962,713),(973,719),(971,735),(965,739),(955,729)]
land+=[Polygon(NW),Polygon(SW),Polygon(rock),Polygon([(1222,1447),(1229,1440),(1239,1437),(1251,1424),(1254,1420),(1262,1437),(1262,1443),(1258,1470),(1257,1472),(1240,1500),(1200,1456)])] 
land.append(Polygon(pts('wall-47')[:]+[(1262,1443),(1240,1440)]).buffer(0))
bad=[i for i,p in enumerate(land) if not p.is_valid]; print('invalid',bad)
L=unary_union([p.buffer(0) for p in land])
sea=box(0,0,2048,2048).difference(L)
g=[p for p in (sea.geoms if hasattr(sea,'geoms') else [sea]) if p.area>300]
print([(round(p.area),[round(v) for v in p.bounds]) for p in g])
def r(c): return 'M'+' L'.join(f'{round(x)},{round(y)}' for x,y in list(c.coords)[:-1])+' Z'
D=' '.join(r(c) for p in g for c in [p.exterior,*p.interiors])
o=open('decor.svg').read()
o=o.replace('data-name="The ring">\n','data-name="The ring">\n'+f'<path id="water.sea" data-layer="water" class="rm-f-water" fill-rule="evenodd" d="{D}"/>\n',1)
for l in open('scratch/lines.txt'):
    a,s=l.rstrip('\n').split('|',1)
    o=o.replace(f'<g id="{a}" ',f'<<{a}>>',1)
    i=o.index('\n',o.index(f'<<{a}>>'))+1
    o=(o[:i]+s+'\n'+o[i:]).replace(f'<<{a}>>',f'<g id="{a}" ')
open('out/decor.svg','w').write(o)
