import json,math
from PIL import Image
T={1:'cave',2:'cave',3:'tunnels',4:'cave',5:'caves',7:'tunnels'}
# rays outward from a centre on the mound: the steepest rise over 1 yalm on each ray, only within the hall
def f(m,c,a0,a1,rmax,name):
  d=json.load(open(f'maps/{m}/heightmap.{T[m]}.json'))['height'];im=Image.open(f'maps/{m}/heightmap.{T[m]}.webp').convert('RGBA');out=[]
  for a in range(a0,a1+1,15):
    h=[]
    for i in range(int(rmax*2)):
      x=c[0]+i/2*math.cos(math.radians(a));y=c[1]+i/2*math.sin(math.radians(a));p=im.getpixel((int(x*2),int(y*2)))
      h.append(d['min']+p[0]/255*(d['max']-d['min']) if p[3] else None)
    b=max(((h[i]-h[i+3],i) for i in range(12,len(h)-3) if h[i] is not None and h[i+3] is not None),default=(0,0));out.append('%d:%.1f@r%d'%(a,b[0],b[1]/2))
  print(m,name,' '.join(out))
f(4,(1062,1058),105,330,34,'mound');f(1,(993,1118),-90,30,30,'mound');f(2,(1255,1115),90,240,34,'S');f(2,(1372,932),-90,60,34,'N');f(5,(832,1058),-120,60,34,'mound');f(7,(1310,828),-30,120,34,'W');f(7,(1385,838),120,270,34,'E');f(3,(925,1250),-60,120,30,'N')
f(3,(925,1310),-90,60,30,'S')
