import sys;sys.path.insert(0,'.')
import measure as M, numpy as np
from scipy import ndimage as nd
from PIL import Image, ImageDraw
X0,Y0,X1,Y1=640,580,1420,1360
r=M.heights('L0',X0,Y0,X1,Y1)
if isinstance(r,tuple): print([getattr(x,'shape',x) for x in r]); r=r[0]
h=np.array(r,float); print(h.shape,np.isnan(h).mean())
s=h.shape[1]/(X1-X0)
nan=np.isnan(h)
i=nd.distance_transform_edt(nan,return_distances=False,return_indices=True)
f=h[tuple(i)]
rng=nd.maximum_filter(f,7)-nd.minimum_filter(f,7)   # 7 cells
big=nd.binary_opening(nan,iterations=6)   # hills, river
near=nd.binary_dilation(big,iterations=14)
np.savez('scratch/b.npz',f=f,rng=rng,near=near,s=s)
for (x,y0,y1) in [(1255,850,870),(755,1296,1320)]: pass
def row(y,xa,xb): print(y,[round(float(f[int((y-Y0)*s),int((x-X0)*s)]),1) for x in np.arange(xa,xb,1)])
row(1310,738,766);row(1275,770,797);row(860,1250,1277);row(1000,803,830);row(1125,866,892)
def col(x,ya,yb): print(x,[round(float(f[int((y-Y0)*s),int((x-X0)*s)]),1) for y in np.arange(ya,yb,1)])
col(960,930,957);col(1150,995,1021);col(1055,978,990);col(790,874,888)
g=np.clip((f+9)/14,0,1)*200
im=np.dstack([g,g,g]).astype('uint8')
im[(rng>2)&~near]=[255,60,60]; im[big]=[40,40,40]
Image.fromarray(im).resize((1950,1950)).save('scratch/rng.png')
