import json
from PIL import Image
T={1:'cave',7:'tunnels',2:'cave',3:'tunnels'}
def H(m,box,st):
  d=json.load(open(f'maps/{m}/heightmap.{T[m]}.json'))['height'];im=Image.open(f'maps/{m}/heightmap.{T[m]}.webp')
  print('map',m,'x',list(range(box[0],box[2]+1,st)))
  for y in range(box[1],box[3]+1,st):
    r=[]
    for x in range(box[0],box[2]+1,st):
      p=im.getpixel((x*2,y*2));r.append('%6.1f'%(d['min']+p[0]/255*(d['max']-d['min'])) if p[3]>0 else '   .  ')
    print(y,' '.join(r))
H(1,(902,1036,936,1070),2);H(1,(1100,976,1132,1004),2);H(1,(1162,1040,1194,1068),2);H(7,(1430,742,1464,776),2);H(2,(1424,972,1450,1000),2)
