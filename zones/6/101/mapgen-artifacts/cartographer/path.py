import numpy as np,json
from PIL import Image
a=np.array(Image.open('heightmap.arena.webp')).astype(float);h=a[...,0]*44.7/255-16.65
P={'strip':[(985,1245),(960,1244),(946,1244),(935,1230),(915,1200),(897,1178),(885,1168),(872,1150),(850,1120),(830,1100)],
'wayW':[(1040,1410),(1070,1416),(1090,1412),(1100,1400),(1140,1410),(1150,1430),(1175,1460)],
'wayW2':[(1040,1395),(1105,1395)],'wayS':[(1160,1480),(1135,1450),(1140,1430)],
'wayE':[(1175,1452),(1150,1436)]}
for k,p in P.items():
  print(k)
  for (x,y),(u,v) in zip(p,p[1:]):
    n=int(max(abs(u-x),abs(v-y))//3)+1
    print(f' ({x},{y})', ' '.join('%.1f'%h[int(y+(v-y)*t/n),int(x+(u-x)*t/n)] for t in range(n)))
# lowest-slope route from the tunnel to each shelf
from skimage.graph import MCP
