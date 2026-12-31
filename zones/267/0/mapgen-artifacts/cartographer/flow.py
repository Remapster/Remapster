import re,xml.etree.ElementTree as E
from PIL import Image,ImageDraw
import numpy as np
r=E.parse('out/drawing.svg').getroot();S=2
im=Image.new('L',(2048*S,2048*S),0);d=ImageDraw.Draw(im)
els=[e for e in r.iter() if e.get('d')]
def subs(s):
  assert not re.search('[a-zHVCQSA]',s.replace('Z','')) ,s[:80]
  return [[tuple(float(v)*S for v in p.split(',')) for p in re.findall(r'-?[\d.]+,-?[\d.]+',q)] for q in s.split('M') if q.strip()]
for e in els:
  if (e.get('data-layer')or'').startswith(('floor','context')):
    m=Image.new('1',im.size,0);
    acc=np.zeros((im.size[1],im.size[0]),bool)
    for q in subs(e.get('d')):
      if len(q)<3: continue
      m=Image.new('1',im.size,0);ImageDraw.Draw(m).polygon(q,fill=1);acc^=np.array(m)
    im.paste(255,mask=Image.fromarray((acc*255).astype('uint8')))
d=ImageDraw.Draw(im)
for e in els:
  if e.get('data-layer')=='walls':
    for q in subs(e.get('d')):
      if 'Z' in e.get('d'): q=q+q[:1]
      d.line(q,fill=0,width=2)
a=np.array(im)>0
lab=np.zeros(a.shape,int);n=0;size={}
from collections import deque
def comp(x,y):
  global n
  X,Y=int(x*S),int(y*S)
  if not a[Y,X]: return None
  if lab[Y,X]: return lab[Y,X]
  n+=1;q=deque([(Y,X)]);lab[Y,X]=n;c=0
  while q:
    y,x=q.popleft();c+=1
    for v,u in((y+1,x),(y-1,x),(y,x+1),(y,x-1)):
      if a[v,u] and not lab[v,u]: lab[v,u]=n;q.append((v,u))
  size[n]=c/S/S;return n
P={'z7f0':(1424,1466),'z7f2':(764,1451),'homepoint':(1188,836),'ice arena':(1300,860),'south of ice':(1320,1000),'wp fs':(1371,1303)}
for k,v in P.items(): print(k,comp(*v))
D=[('F-8',816,988,817,999),('G-9',865,1100,877,1100),('H-7',1040,923,1039,912),('H-8',1040,989,1041,1000),('I-8',1168,957,1168,969),('H-9',1088,1196,1077,1197),('I-10',1168,1213,1167,1224),('G-10a',863,1229,851,1228),('G-10b',865,1323,876,1323),('H-10',992,1324,981,1324),('H-11',1040,1340,1041,1351)]
for k,x,y,u,v in D: print(k,comp(x,y),'->',comp(u,v))
print(size)
