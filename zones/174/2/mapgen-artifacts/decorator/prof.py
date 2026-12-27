from PIL import Image
import numpy as np
a=np.array(Image.open('heightmap.tunnel.webp').convert('RGBA')).astype(int)
import json
j=json.load(open('heightmap.tunnel.json'))
print(a[620,1012],a[500,800])
def h(x,y): return -19.85+a[int(round(y)),int(round(x)),0]*0.3145
for n,(x0,y0,x1,y1) in {'N':(1002,660,1022,560),'E2':(1140,960,1165,1040),'mid':(985,1135,1070,1175),'SW':(790,1500,770,1590),'M1':(885,1000,905,1080),'S':(890,1520,950,1530),'plainramp E tunnel':(1270,740,1400,790)}.items():
    L=int(((x1-x0)**2+(y1-y0)**2)**.5)
    print(n,' '.join(f'{h(x0+(x1-x0)*t/L,y0+(y1-y0)*t/L):.1f}' for t in range(0,L+1,2)))
