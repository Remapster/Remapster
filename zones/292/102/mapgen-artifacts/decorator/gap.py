from PIL import Image
import numpy as np
im=np.asarray(Image.open('preview/map.png').convert('L')).astype(int)
k=im.shape[0]/2048
W,H=im.shape[1],im.shape[0]
# a tree is not a straight grid line: drop rows and columns of the grid (64+128n)
m=im<np.median(im[int(90*k):int(120*k)])-8
for n in range(16):
    c=int((64+128*n)*k); r=int(4*k)
    m[max(0,c-r):c+r,:]=0; m[:,max(0,c-r):c+r]=0
def free(w,h):
    out=[]
    for y in range(80,1968-int(h)+1,2):
        for x in range(80,1968-int(w)+1,8):
            b=m[int((y-16)*k):int((y+h+16)*k),int((x-16)*k):int((x+w+16)*k)]
            if y<100 or y>1968-h-20:
                if not b.any(): out.append((x,y))
    return out
for s in (1,.8,.7):
    f=free(697*s,131*s); print(s,len(f),f[:1],f[-1:])
top=[]
for x in range(100,1700,50):
    c=m[int(80*k):int(600*k),int(x*k):int((x+50)*k)].any(1); top.append((x,80+int(c.argmax()/k)))
print(top)
