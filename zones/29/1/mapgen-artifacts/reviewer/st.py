import json,re,math
d=open("drawing.svg").read()
segs=[]
for p in re.findall(r' d="([^"]*)"',d):
  pts=None
  for c in re.findall(r'([MLZz])\s*([-\d.]+)?[ ,]?([-\d.]+)?',p):
    if c[0] in 'Zz':
      if pts and pts[0]!=pts[-1]: segs.append((pts[-1],pts[0]))
      continue
    q=(float(c[1]),float(c[2]))
    if c[0]=='M': pts=[q]
    else: segs.append((pts[-1],q)); pts.append(q)
def dist(p,s):
  (ax,ay),(bx,by)=s; dx,dy=bx-ax,by-ay; L=dx*dx+dy*dy
  t=0 if L==0 else max(0,min(1,((p[0]-ax)*dx+(p[1]-ay)*dy)/L))
  return math.hypot(p[0]-ax-t*dx,p[1]-ay-t*dy)
for f in json.load(open("stops.geojson"))["features"]:
  c=f["geometry"]["coordinates"]
  m=[min(dist(p,s) for s in segs) for p in c]
  if max(m)>9: print(f["id"],f["properties"]["length"],f["properties"].get("h"),[round(x) for x in c[0]+c[-1]],"max",round(max(m),1),"min",round(min(m),1))
print(len(segs))
