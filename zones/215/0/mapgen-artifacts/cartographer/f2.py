import sys;sys.path.insert(0,'scratch')
from lib import *
s=open('scratch/r0.svg').read();E={a['id']:a for a in els('scratch/r0.svg')}
p,c=E['wall-515']['subs'][0];print('closed',c,'tail',p[-6:])
i=p.index((1430,1220));assert i==5
tail=p[i+1:]
while tail[-1] in((1437,1226),(1437,1230)):tail.pop()
print('new tail end',tail[-3:])
q=[(1432,1217),(1429,1219),(1428,1221),(1428,1224),(1431,1228)]
new=list(reversed(q))+tail      # path runs from the foot's south end north to (1435,1210) and round
old_g,new_g=shapely.Polygon(p).buffer(0),shapely.Polygon(new);assert new_g.is_valid
rock=[(1434,1220),(1437,1218),(1440,1218),(1443,1220),(1444,1223),(1441,1225),(1437,1226),(1434,1223)]
R=shapely.Polygon(rock)
F=poly(E['floor-200']).union(old_g.difference(new_g).buffer(1.3)).difference(new_g).difference(R)
print(F.geom_type,round(new_g.distance(R),1))
if F.geom_type!='Polygon':print([g.area for g in F.geoms]);F=max(F.geoms,key=lambda g:g.area)
P=lambda r:'M'+' L'.join('%g,%g'%v for v in r)+' Z'
def put(i,d):
    global s
    s,n=re.subn(r'(<path id="%s" [^>]* d=")[^"]*'%i,lambda m:m.group(1)+d,s);assert n==1
put('wall-515',P(new))
put('floor-200',' '.join(P([(round(x,1),round(y,1)) for x,y in list(r.coords)[:-1]]) for r in [F.exterior,*F.interiors] if shapely.Polygon(r).area>.05))
nid=max(int(x) for x in re.findall(r'id="wall-(\d+)["_.]',s))+1
m=re.search(r'<path id="wall-515" [^>]*/>\n',s)
s=s[:m.end()]+'<path id="wall-%d" data-layer="walls" class="rm-s-wall" d="%s"/>\n'%(nid,P(rock))+s[m.end():]
open(SVG,'w').write(s);print('rock wall-%d'%nid)
