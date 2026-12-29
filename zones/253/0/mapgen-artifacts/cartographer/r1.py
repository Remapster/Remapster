import re,json,numpy as np
from PIL import Image
p='out/drawing.svg'; s=open(p).read()
i=s.index('id="ledge-ta6d48"'); a=s.index('L1273,1321 L1284,1323',i); e='L1294,1306 L1298,1300'; b=s.index(e,a)+len(e)
assert s[a:b].count('"')==0
s=s[:a]+'L1271,1311 L1270,1316 L1273,1321 L1280,1323 L1287,1321 L1290,1317 L1290,1311 L1294,1304 L1298,1300'+s[b:]
open(p,'w').write(s)
im=np.array(Image.open('heightmap.surface.webp'))[...,0].astype(int); H=lambda x,y:-28.95+im[int(y*4),int(x*4)]/255*345.4
def flat(lid,d):
  n=[int(v) for v in re.findall(r'\d+',d)]; P=list(zip(n[::2],n[1::2])); run=[]
  for (x0,y0),(x1,y1) in zip(P,P[1:]):
    L=np.hypot(x1-x0,y1-y0)
    if not L: continue
    nx,ny=-(y1-y0)/L,(x1-x0)/L
    for t in np.arange(0,L,2):
      x,y=x0+(x1-x0)*t/L,y0+(y1-y0)*t/L
      v=[H(x+nx*k,y+ny*k) for k in range(-7,8)]
      if max(v)-min(v)<2.8: run.append((round(x),round(y)))
  print(lid,'flat px',len(run)*2,run[:40])
for m in re.finditer(r'id="((?:ledge|wall)-[^"]*)" data-layer="walls" class="rm-s-wall"[^>]* d="([^"]*)"',s): flat(*m.groups())
