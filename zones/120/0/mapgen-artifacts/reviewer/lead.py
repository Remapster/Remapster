import re,xml.etree.ElementTree as ET
from shapely.geometry import LineString
W=[]
for e in ET.parse('drawing.svg').iter():
    d=e.get('d')
    if not d or not re.search(r'rm-s-|rm-f-floor|rm-f-paper',e.get('class','')): continue
    for sub in re.split('(?=M)',d):
        n=[float(x) for x in re.findall(r'-?\d+\.?\d*',sub)]
        if len(n)<4: continue
        p=list(zip(n[::2],n[1::2]))
        if 'Z' in sub: p.append(p[0])
        W.append((e.get('id'),LineString(p)))
A=(1352,1205)
for pts in ([(1348,1226),(1480,1345)],[(1346,1222),(1480,1345)],[(1388,1206),(1480,1345)]):
    l=LineString([A]+pts)
    hit=[(i) for i,g in W if g.intersects(l)]
    near=sorted((round(g.distance(l),1),i) for i,g in W if not g.intersects(l))[:4]
    print(pts,round(l.length),hit,near)
