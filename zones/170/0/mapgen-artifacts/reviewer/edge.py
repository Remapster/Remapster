import numpy as np
from PIL import Image
h=np.asarray(Image.open('heightmap.street.webp').convert('RGBA')).astype(float)[:,:,0]*(38.3/255)-20.57
def row(y,x0,x1):print('y',y,'x',x0,' '.join('%.1f'%h[y,x] for x in range(x0,x1,2)))
def diag(x,y,dx,dy,n):print('from',x,y,' '.join('%.1f'%h[round(y+dy*i),round(x+dx*i)] for i in range(0,n,2)))
print('K-5/K-6 shelf');[row(y,1362,1402) for y in range(630,770,15)]
print('K-4 shelf, outwards to north-east')
for x,y in((1325,540),(1332,548),(1340,557),(1348,566),(1355,575),(1362,585)):diag(x,y,.75,-.66,46)
print('J-6');[row(y,1246,1290) for y in range(700,775,10)]
print('J-11');[row(y,1246,1290) for y in range(1370,1450,10)]
print('K-11');[row(y,1362,1402) for y in range(1385,1455,10)]
