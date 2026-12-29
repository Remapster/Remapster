# where one can walk from the tunnel's mouth, by steps of the raw heights; limit in yalm per sample
import json,numpy as np
from PIL import Image,ImageDraw
x0,y0,x1,y1=860,730,1240,1156
I=np.array(Image.open('heightmap.island.webp').crop((x0*4,y0*4,x1*4,y1*4))).astype(float)
h=I[...,0]*73.8/255-16.45; ok=I[...,3]>0
from collections import deque
out=np.stack([np.clip((h+9)/40,0,1)*150+80]*3,-1); out[~ok]=255
H,W=h.shape; prev=np.zeros_like(ok)
for lim,col in ((1.05,(60,190,90)),(1.5,(240,200,60)),(1.8,(240,120,40))):
  seen=np.zeros_like(ok); st=(int((1065-y0)*4),int((1007-x0)*4)); seen[st]=1; q=deque([st])
  while q:
    a,b=q.popleft()
    for da,db in((0,1),(1,0),(0,-1),(-1,0)):
      c,d=a+da,b+db
      if 0<=c<H and 0<=d<W and ok[c,d] and not seen[c,d] and abs(h[c,d]-h[a,b])<=lim: seen[c,d]=1;q.append((c,d))
  new=seen&~prev; out[new]=out[new]*.5+np.array(col)*.5; prev|=seen
  print(lim,seen.sum(),{n:bool(seen[int((y-y0)*4)-3:int((y-y0)*4)+4,int((x-x0)*4)-3:int((x-x0)*4)+4].any()) for n,x,y in(('SW',953,1029),('low',1026,930),('E',1164,945),('N',1091,775),('NWcorr',944,890),('Wpath',945,940),('S',1000,1125),('hillE',1100,875),('shelf',1100,1000),('islandtop',985,940),('ridge',1005,1020),('mid',1040,880))})
im=Image.fromarray(out.astype('uint8'));d=ImageDraw.Draw(im)
for x in range(864,x1,32): d.line([((x-x0)*4,0),((x-x0)*4,H)],fill=(120,130,200));d.text(((x-x0)*4+2,1),str(x),fill=(0,0,160))
for y in range(736,y1,32): d.line([(0,(y-y0)*4),(W,(y-y0)*4)],fill=(120,130,200));d.text((1,(y-y0)*4+1),str(y),fill=(0,0,160))
im.save('scratch/flood.png')
