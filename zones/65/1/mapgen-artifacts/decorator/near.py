import re,sys,json
import xml.etree.ElementTree as ET
r=ET.parse('drawing.svg').getroot()
pts={'c4':(386,543),'e9':(570,1183),'g9n':(897,1124),'g9s':(900,1183),'i10':(1153,1242),'k11':(1407,1376)}
for k,(x,y) in pts.items():
  print(k)
  for e in r.iter():
    d=e.get('d') or e.get('points') or ' '.join(e.get(a,'') for a in('x1','y1','x2','y2'))
    if 'ledge' in (e.get('id') or '')+(e.get('class') or ''):
      n=list(map(float,re.findall(r'-?\d+\.?\d*',d)))
      if any(abs(a-x)<30 and abs(b-y)<30 for a,b in zip(n[::2],n[1::2])): print(' ',e.get('id'),e.get('class'),d[:300])
