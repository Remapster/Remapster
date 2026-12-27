import sys;sys.path.insert(0,'scratch')
from base import FL
from shapely.geometry import Point,box
s=FL[0][1]
# narrowest erosion at which gorge floors connect to the surface
pts={'surface':(1360,900),'K-gorge S':(1400,790),'K-gorge N':(1345,730),'H gorge':(1070,815),'F gorge':(760,780),'NW':(440,620),'W':(650,1080),'north':(1390,660),'exitN':(577,470)}
for r in (0,.2,.4,.8,1.2,2,3):
    e=s.buffer(-r) if r else s
    g=list(getattr(e,'geoms',[e]))
    print(r,{k:next((i for i,a in enumerate(g) if a.distance(Point(p))<1),None) for k,p in pts.items()})
