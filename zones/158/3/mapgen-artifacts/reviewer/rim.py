import math
from PIL import Image
im=Image.open('heightmap.L0.webp').load()
def h(x,y):
    p=im[round(x),round(y)]
    return None if p[3]==0 else 172+p[0]/255*12.001
for cy,n in((832,'NE'),(1216,'SE')):
    print(n,'deg from north clockwise: rim top (r14-24) / floor (r28)')
    for a in range(0,360,15):
        s,c=math.sin(math.radians(a)),-math.cos(math.radians(a))
        r=[h(1216+s*k/2,cy+c*k/2) for k in range(28,48)]; r=[v for v in r if v]
        f=h(1216+s*28,cy+c*28)
        print(a, max(r) and round(max(r),2) if r else None, f and round(f,2), round(max(r)-f,2) if r and f else '')
