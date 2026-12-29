import sys; sys.path.insert(0,'scratch')
from h import *
import warnings; warnings.filterwarnings('ignore')
from scipy import ndimage as nd
from PIL import Image
Z=np.nanmax(H,0)                      # topmost seen
fin=np.isfinite(Z)
# tor pixels with no height: nearest height on tor
idx=nd.distance_transform_edt(~(fin&(T|G)),return_distances=False,return_indices=True)
Zf=Z[idx[0],idx[1]]
fl=T|G
steps=np.zeros_like(T)
def st(a,b,za,zb): return a&b&(np.abs(za-zb)>1)
s=st(fl[:,:-1],fl[:,1:],Zf[:,:-1],Zf[:,1:]); steps[:,:-1]|=s
s=st(fl[:-1],fl[1:],Zf[:-1],Zf[1:]); steps[:-1]|=s
if __name__=='__main__':
    print('step px within floor',steps.sum(), 'near tor',(steps&nd.binary_dilation(T,iterations=2)).sum())
    lo,hi=-25,37
    import colorsys
    g=np.clip((Zf-lo)/(hi-lo),0,1)
    rgb=np.zeros(Z.shape+(3,),np.uint8)
    q=g*4; rgb=np.stack([np.interp(q,[0,1,2,3,4],c) for c in ([20,0,60,255,200],[40,190,220,210,30],[200,220,60,0,20])],-1).astype(np.uint8)
    rgb[~fl]=(150,150,150); rgb[steps]=(255,255,255); rgb[T&~fin]=rgb[T&~fin]//2
    oldl=unary_union([poly(C[k][1]) for k in C if re.match(r'cliff-\d',k)])
    L=shapely.contains_xy(oldl,u,v); 
    Image.fromarray(rgb).resize((608*3,704*3),0).save('scratch/z.png')
    rgb[L]=(0,0,0); Image.fromarray(rgb).resize((608*3,704*3),0).save('scratch/zl.png')
