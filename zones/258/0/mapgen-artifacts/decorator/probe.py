from PIL import Image; import numpy as np,json
print(open('heightmap.waterways.json').read())
for f in ('water.webp','heightmap.waterways.webp'):
    a=np.asarray(Image.open(f)); print(f,a.shape,a.dtype,[np.unique(a[...,i])[:12] for i in range(a.shape[2])])
