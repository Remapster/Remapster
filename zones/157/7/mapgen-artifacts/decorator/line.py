from PIL import Image
import numpy as np, math
im=np.asarray(Image.open('gamemap.webp').convert('L')).astype(float)
# darkest ring point along rays from (1024,1024), map px -> image px (shift 4,3)/4
from scipy.ndimage import map_coordinates, gaussian_filter
d=gaussian_filter(im,6)-gaussian_filter(im,.6)
for a in range(0,360,5):
    r=np.arange(415,560,1.)
    x=1024+r*math.cos(math.radians(a)); y=1024+r*math.sin(math.radians(a))
    v=map_coordinates(d,[(y+3)/4-.5,(x+4)/4-.5],order=1)
    i=np.argsort(v)[::-1][:1][0]
    print(a,round(x[i]),round(y[i]),int(r[i]),round(v[i],1))
