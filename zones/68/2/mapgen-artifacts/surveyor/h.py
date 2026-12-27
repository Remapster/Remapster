from PIL import Image
import numpy as np,json,re
im=Image.open('views/cave-depth-115-132.5-265.png');print(im.size,im.mode)
a=np.array(im.convert('RGB')).astype(int)
print(a[:3,:3].tolist()); 
W=im.size[0]
# find frame margin: guess as in tex view (34 px at 1280)
for m in (0,34): 
    s=(W-(80 if m else 0))/265
    for (u,v,h) in [(192,256,-8.3),(245,263,-38.1),(300,291,-36.75),(332,220,-39.5),(149,245,-8.4),(164,296,-14.5)]:
        x=int(m+(u-115)*s);y=int(m+(v-132.5)*s); print(m,u,v,h,a[y,x].tolist(),end=' ; ')
    print()
