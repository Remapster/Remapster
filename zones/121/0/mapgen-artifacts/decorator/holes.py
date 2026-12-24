from PIL import Image; import numpy as np
from scipy import ndimage as N
# x1 texture crop starts at (520,480)
im=np.asarray(Image.open('views/texture.forest-520-480-1560-1660-x1.png').convert('RGB')).astype(int)
w=im.min(2)>200
l,n=N.label(w)
# erode-open to split holes joined to outside
for i,s in enumerate(N.find_objects(l),1):
    h=s[0].stop-s[0].start;v=s[1].stop-s[1].start;a=(l[s]==i).sum()
    if 10<=h<=24 and 10<=v<=24 and a>110:
        print((s[1].start+s[1].stop)//2+520,(s[0].start+s[0].stop)//2+480,v,h,a)
