from PIL import Image
import numpy as np
im=Image.open('heightmap.hall.webp'); a=np.asarray(im).astype(int); print(im.mode,a.shape)
g=a[...,0] if a.ndim==3 else a
def run(n,v,o):
    print(n,[(o+i+1,round(float(v[i+1]-v[i])*0.1392,2)) for i in range(len(v)-1) if v[i+1]!=v[i]])
run('y@1000',g[1000:1408,1000],1000)
run('x@1380',g[1380,972:1181],972)
run('y@1150',g[1351:1605,1150],1351)
run('x@760',g[760,896:1104],896)
