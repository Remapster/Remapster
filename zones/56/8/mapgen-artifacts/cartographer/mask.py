import json,numpy as np
from PIL import Image
from scipy import ndimage as nd
m=json.load(open('heightmap.street.json'));print({k:(v if len(str(v))<400 else '...') for k,v in m.items()})
im=Image.open('heightmap.street.webp');print(im.size,im.mode);a=np.array(im);print(a.shape,a.dtype)
print(a[500:504,1700:1704] if a.shape[0]<2000 else a[2000,1700:1704])
