import re,xml.etree.ElementTree as E
from shapely.geometry import LineString,Point,box
L=[]
for e in E.parse('drawing.svg').iter():
    if e.get('data-layer') in('walls','ledges') and e.get('d'):
        n=[float(x) for x in re.findall(r'-?\d+\.?\d*',e.get('d'))]
        p=list(zip(n[::2],n[1::2])); 
        if e.get('d').strip().endswith('Z'): p.append(p[0])
        L.append((e.get('id'),LineString(p)))
T={'1':(735.7,894),'8':(1089.7,895),'10':(991.7,1051),'6':(863.7,1183),'11':(1215.7,1019),'12':(1055.7,1273)}
front={'1':'s','8':'s','10':'s','6':'e','11':'e','12':'n'}
for k,(x,y) in T.items():
    w=16 if len(k)==1 else 28; h=22
    tw=box(x,y,x+33,y+38); best=[]
    f={'s':box(x+8,y+38,x+25,y+48),'e':box(x+33,y+12,x+43,y+38),'n':box(x+8,y-10,x+25,y)}[front[k]]
    for cx in range(int(x)-40,int(x)+75):
        for cy in range(int(y)-40,int(y)+80):
            b=box(cx-w/2,cy-h/2,cx+w/2,cy+h/2)
            if b.distance(tw)<2 or b.intersects(f): continue
            if min(l.distance(b) for _,l in L)<4.5: continue
            best.append((round(b.distance(tw),1),cx,cy))
    now=box(x+16-w/2,y-5-h,x+16+w/2,y-5)
    print(k,'now meets',[i for i,l in L if l.intersects(now)],'free:',sorted(best)[:3],len(best))
