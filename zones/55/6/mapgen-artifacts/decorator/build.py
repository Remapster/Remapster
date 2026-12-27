import pickle,re
from shapely.geometry import Polygon
f=max(pickle.load(open('scratch/faces.pkl','rb')),key=lambda f:f.area)
def ring(r):
    out=[]
    for x,y in list(r.coords)[:-1]:
        p=(round(x),round(y))
        if not out or out[-1]!=p: out.append(p)
    return 'M'+' L'.join(f'{x} {y}' for x,y in out)+' Z'
f=f.simplify(0.4)
print(len(f.exterior.coords),[len(i.coords) for i in f.interiors],[[round(v) for v in i.bounds] for i in f.interiors])
water='<path id="water.sea" data-layer="water" class="rm-f-water" fill-rule="evenodd" d="%s"/>'%' '.join([ring(f.exterior)]+[ring(i) for i in f.interiors])
def st(i,pts): return '<path id="%s" data-layer="stairs" class="rm-s-stair" d="M%s %s L%s %s"/>'%(i,*pts)
wreck=[st(f'stair-{k+1}',p) for k,p in enumerate([
 (998,1348,1005,1353),(995,1351,1002,1356),(993,1355,999,1359),
 (1007,1355,1014,1360),(1004,1358,1011,1363),(1002,1361,1008,1366),
 (979,1370,985,1375),(976,1374,982,1379),(974,1377,980,1382),
 (967,1392,972,1396),(965,1395,969,1399)])]
D='data-layer="decorations" class="rm-s-decoration"'
wreck+=[f'<path id="wreck.hatch-1" {D} d="M1009 1340 L1019 1348 L1015 1353 L1005 1345 Z"/>',
 f'<path id="wreck.hatch-2" {D} d="M991 1360 L1001 1368 L996 1374 L986 1366 Z"/>']
R='data-layer="decorations" class="rm-f-paper rm-s-decoration"'
P=[[(859,967),(867,964),(875,967),(875,972),(869,978),(860,975)],[(835,984),(840,982),(846,987),(845,992),(840,998),(835,992)],
[(860,987),(865,987),(866,994),(869,1000),(867,1004),(862,1003),(859,995)],[(871,985),(877,982),(882,986),(880,990),(875,991)],
[(853,1007),(860,1008),(865,1015),(865,1021),(860,1023),(854,1017),(851,1012)]]
def smooth(p):
    m=[((a[0]+b[0])/2,(a[1]+b[1])/2) for a,b in zip(p,p[1:]+p[:1])]
    d='M%g %g'%m[-1]
    for a,b in zip(p,m): d+=' Q%g %g %g %g'%(*a,*b)
    return d+' Z'
rocks=[smooth(p) for p in P]
atoll=[water]+[f'<path id="rock-{i+1}" {R} data-unreached="1" d="{d}"/>' for i,d in enumerate(rocks)]
atoll+=[f'<path id="coast-south" {D} d="M810 1152 L820 1160 L825 1174 L824 1188 L812 1200 L796 1210"/>']
s=open('decor.svg').read()
s=s.replace('data-name="Ilrusi Atoll">\n','data-name="Ilrusi Atoll">\n'+'\n'.join(atoll)+'\n').replace('data-name="Wreck">\n','data-name="Wreck">\n'+'\n'.join(wreck)+'\n')
open('out/decor.svg','w').write(s)
