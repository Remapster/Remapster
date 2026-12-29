from PIL import Image
import numpy as np
from scipy import ndimage as nd
im=np.array(Image.open('views/texture.field-64-64-1984-1984-x1.png').convert('L'))
l,n=nd.label(im>235)
trees=[(716,726),(748,824),(591,889),(785,919),(692,1047),(624,1166),(820,1016),(948,1010),(1007,983),(1011,1050),(849,1298),(788,1394),(853,1332),(883,1370),(975,1394),(1069,1425),(1135,1399),(1197,1202),(1326,1234),(1294,1305),(1328,1456),(1397,1463),(1264,1553)]
for i,s in enumerate(nd.find_objects(l),1):
    a=(l[s]==i).sum(); h=s[0].stop-s[0].start; w=s[1].stop-s[1].start
    if 180<a<420 and 14<h<24 and 14<w<24:
        x=(s[1].start+s[1].stop)//2+64; y=(s[0].start+s[0].stop)//2+64
        ring=np.array(nd.binary_dilation(l==i,iterations=4)&(l!=i)); dark=(im[ring]<120).mean()
        t=min(np.hypot(x-a_,y-b_) for a_,b_ in trees)
        if dark>.6: print(x,y,a,round(dark,2),'TREE' if t<20 else 'bare')
