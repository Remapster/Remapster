import re,sys
from PIL import Image,ImageDraw
import json
s=open('views/walls-all.svg').read(); t=open('views/walls-forest.svg').read()

for n,x in(('def',s),('14',t)):
  for name,b in (('NW',(148,178,168,198)),('T',(190,156,210,176)),('S',(244,380,264,400))):
    k=0
    for m in re.finditer(r'<(?:path|polyline)[^>]*?\sd="([^"]+)"',x):
      v=[float(q) for q in re.findall(r'-?\d+\.?\d*',m.group(1))]
      if any(b[0]<=a/4<=b[2] and b[1]<=c/4<=b[3] for a,c in zip(v[::2],v[1::2])): k+=1; print(n,name,m.group(1)[:230])
