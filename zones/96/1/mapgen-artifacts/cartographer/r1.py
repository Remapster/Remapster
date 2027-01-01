import json,re
from shapely.geometry import LineString,Point
p='out/drawing.svg';s=open(p,encoding='utf-8',newline='').read()
for t in 't2961a t34cad t4d6fa tebc27 t57dc2'.split():
    s,n=re.subn(r'<path id="ledge-%s"[^>]*/>\r?\n'%t,'',s);assert n==1
F=[(948,562),(916,594),(942,628),(847,945),(1073,1048),(1200,1137),(1176,1231),(1140,1262),(1140,1298),(776,1329),(812,1330),(776,1361),(593,1493),(657,1679),(1392,1105),(1364,1102),(1554,1132),(978,590)]
X=[(943,719),(1172,1134),(1139,1172),(1129,1161),(1173,1193),(1111,1333)]
A=json.load(open('scratch/arcs.json'));k=20;ids=[]
used=set()
for m in F+X:
    o=min(A,key=lambda o:LineString(o['pts']).distance(Point(m))+Point(o['mid']).distance(Point(m)))
    assert Point(o['mid']).distance(Point(m))<4 and tuple(o['mid']) not in used,(m,o);used.add(tuple(o['mid']))
    q=[(int(x),int(y)) for x,y in LineString(o['pts']).simplify(.6).coords]
    x,y=m; g='southwest-canyon' if x<700 else 'main-canyons' if x<1300 else 'east-canyon' if x<1490 else 'east-valley'
    i=f'ledge-{k}';k+=1;assert f'"{i}"' not in s;ids.append(i)
    el=f'<path id="{i}" class="rm-s-wall" data-layer="walls" d="M'+' L'.join(f'{a},{b}' for a,b in q)+'"/>\n'
    a=s.index(f'<g id="{g}"');e=s.index('</g>',a);s=s[:e]+el+s[e:]
    print(i,g,m,o['len'],o['jump'],o['mx'],q)
open(p,'w',encoding='utf-8',newline='').write(s)
json.dump(ids,open('scratch/r1ids.json','w'))
