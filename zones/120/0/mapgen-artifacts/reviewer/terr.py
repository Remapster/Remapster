import json,re,sys
from shapely.geometry import LineString,Point
from shapely.ops import unary_union
import xml.etree.ElementTree as ET
t=[r['text'] for r in json.load(open('cartographer.feedback.json'))['remarks']]
segs=re.split(r'\((\d+)\) ',t[0])
lines={}
for i in range(1,len(segs),2):
    pts=[tuple(map(int,p.split(','))) for p in re.findall(r'\d{3,4},\d{3,4}',segs[i+1])]
    lines[int(segs[i])]=pts
ch=[[(854,834),(915,891),(940,925)],[(962,955),(975,977)],[(1101,1132),(1108,1153),(1124,1202),(1142,1227),(1153,1265),(1155,1291)]]
for k,c in enumerate(ch): lines[100+k]=c
g=[];ids=[]
def nums(d): return [float(x) for x in re.findall(r'-?\d+\.?\d*',d)]
cmds=set()
for e in ET.parse('drawing.svg').iter():
    c=e.get('class','')
    if not re.search(r'rm-s-(wall|ledge)',c): continue
    tag=e.tag.split('}')[-1]
    d=e.get('d') or e.get('points')
    if not d: continue
    cmds|=set(re.findall('[A-Za-z]',d))
    for sub in re.split('(?=M)',d):
        n=nums(sub)
        if len(n)<4: continue
        p=list(zip(n[::2],n[1::2]))
        if 'Z' in sub or tag=='polygon': p.append(p[0])
        g.append(LineString(p));ids.append(e.get('id'))
print(cmds,len(g))
u=unary_union(g)
for k,p in lines.items():
    l=LineString(p);bad=[];n=int(l.length/2)
    for i in range(n+1):
        q=l.interpolate(i*2)
        dd=u.distance(q)
        if dd>3: bad.append((round(q.x),round(q.y),round(dd,1)))
    print(k,round(l.length),'bad',len(bad),bad[:12])
