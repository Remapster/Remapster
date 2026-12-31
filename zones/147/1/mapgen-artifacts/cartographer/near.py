import re
s=open("out/drawing.svg").read()
R={"J1":(1304,869),"J2":(1240,934),"K":(1382,937),"E":(667,1238)}
for i,l,d in re.findall(r'<path id="([^"]+)"[^>]*data-layer="([^"]+)"[^>]* d="([^"]*)"',s):
  for sub in re.findall(r'M[^M]*',d):
    P=[tuple(map(int,q.split(','))) for q in re.findall(r'-?\d+,-?\d+',sub)]
    for k,(x,y) in R.items():
      h=[(n,p) for n,p in enumerate(P) if abs(p[0]-x)<22 and abs(p[1]-y)<22]
      if h: print(k,i,l,len(P),h)
