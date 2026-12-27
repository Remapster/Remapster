import re,sys
from xml.etree import ElementTree as T
r=T.parse('drawing.svg').getroot()
boxes=[(465,1285,570,1450),(1200,1030,1300,1135),(1385,1395,1420,1470),(1290,1495,1400,1592),(1150,650,1230,775),(630,640,720,710)]
for b in boxes:
  print(b)
  for e in r.iter():
    if 'path' in e.tag and e.get('data-layer') in('walls',):
      p=[tuple(map(float,x.split(','))) for x in re.findall(r'-?[\d.]+,-?[\d.]+',e.get('d'))]
      if any(b[0]<=x<=b[2] and b[1]<=y<=b[3] for x,y in (p[0],p[-1])) or 0:
        print(' ',e.get('id'),p[0],p[-1],'closed' if 'Z' in e.get('d') else '',e.get('data-unreached') or '')
