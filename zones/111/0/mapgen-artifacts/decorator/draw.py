import json, re, subprocess, os
from shapely.geometry import Polygon, shape, box, LineString
from shapely.ops import unary_union
B='./'
def run(*a): return subprocess.run([B+'mgpy',*a],capture_output=True,text=True,check=True).stdout
m=json.loads(run('measure.py','water','1300','500','1984','1470','--json'))
def polys(d):
    out=[]
    for s in re.findall(r'M([^MZ]*)Z',d):
        out.append(Polygon([tuple(map(float,p.split(','))) for p in s.replace('L',' ').split()]))
    return out
water=unary_union([p.buffer(0) for q in m['polygons'] for p in polys(q['d'])[:1]])
floor=re.search(r"MULTI.*|POLY.*",run('svgq.py','floor','L0'))
from shapely import wkt
floor=wkt.loads(floor.group(0))
# the coast north and south of the terrain model, as the game's map draws it (shifted to the data)
north=[(1500,520),(1486,536),(1475,560),(1464,578),(1460,598),(1447,622),(1436,642),(1428,668),(1424,694),(1416,722),(1411,752),(1402,778),(1398,806),(1399,838),(1392,866)]
south=[(1415,1318),(1417,1346),(1420,1372),(1428,1396),(1436,1420),(1442,1440),(1448,1456)]
sea=Polygon(north+[(1392,900),(1310,905),(1310,1200),(1387,1262),(1396,1322)]+south+[(1976,1456),(1976,520)])
w=sea.intersection(water).difference(floor.buffer(0.5))
w=max(getattr(w,'geoms',[w]),key=lambda g:g.area).simplify(1.0)
w=Polygon(w.exterior)
print(w.is_valid,w.bounds,len(w.exterior.coords))
P=lambda c:' L'.join(f'{round(x)},{round(y)}' for x,y in c)
c=list(w.exterior.coords)[:-1]
# the coast: from its north end to its south end, on the shore side
i=min(range(len(c)),key=lambda k:abs(c[k][0]-1500)+abs(c[k][1]-520)); j=min(range(len(c)),key=lambda k:abs(c[k][0]-1448)+abs(c[k][1]-1456))
r=c[i:]+c[:i]; k=r.index(c[j]); a=r[:k+1]; b=[r[0]]+r[k:][::-1]
co=min((a,b),key=lambda l:max(x for x,y in l)); 
wall=floor.boundary.buffer(5)
lines=LineString(co).difference(wall); lines=[g for g in getattr(lines,'geoms',[lines]) if g.length>15]
print([ (g.coords[0],g.coords[-1],round(g.length)) for g in lines])
def add(area,xml):
    print(subprocess.run([B+'mgpy','svgq.py','add',area,xml],capture_output=True,text=True))
add('eastern-shore',f'<path id="water.sea" data-layer="water" class="rm-f-water" d="M{P(c)}Z"/>')
for n,g in enumerate(lines): add('eastern-shore',f'<path id="water.coast-{n+1}" data-layer="water" class="rm-s-water_edge" d="M{P(g.coords)}"/>')
for area,i,l in(('central-terraces','middle','ledge-ta90bb'),('eastern-shore','north','ledge-t092af'),('southern-canyon','south','ledge-tedd0a')):
    d=re.search(f'id="{l}"[^>]* d="([^"]+)"',open(B+'drawing.svg').read()).group(1)
    add(area,f'<path id="water.pit-{i}" data-layer="water" class="rm-f-water" d="{d}"/>')
for n,x,y in(('west',752,912),('north',1104,912),('middle',1008,1072),('east',1232,1040),('southwest',880,1200),('south',1072,1296)):
    add('psoxja-tower-'+n,f'<use id="tower-{n}" data-layer="landmarks" href="#rm-tower" x="{x-15}" y="{y+14-32}" width="30" height="34"/>')
for n,x in(('west',1225),('east',1271)):
    add('feiyin-gate',f'<path id="gate-fang-{n}" data-layer="landmarks" class="rm-s-building" d="M{x},595 L{x+5},601 L{x},608 L{x-5},601Z"/>')
