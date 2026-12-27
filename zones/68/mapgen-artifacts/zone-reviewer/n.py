import json,math
from PIL import Image
T={1:'cave',2:'cave',3:'tunnels',4:'cave',7:'tunnels'}
def H(m,b,st=3):
  d=json.load(open(f'maps/{m}/heightmap.{T[m]}.json'))['height'];im=Image.open(f'maps/{m}/heightmap.{T[m]}.webp').convert('RGBA')
  print('map',m,'x',list(range(b[0],b[2]+1,st)))
  for y in range(b[1],b[3]+1,st):
    print(y,' '.join('%6.1f'%(d['min']+p[0]/255*(d['max']-d['min'])) if p[3] else '   .  ' for p in (im.getpixel((x*2,y*2)) for x in range(b[0],b[2]+1,st))))
H(7,(1164,806,1206,842));H(3,(1096,1166,1126,1196));H(2,(1296,970,1338,1010));H(2,(904,1042,946,1078));H(1,(845,1108,885,1140));H(2,(660,918,700,948))
