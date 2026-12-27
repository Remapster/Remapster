import numpy as np
from PIL import Image
from scipy import ndimage as ni
X0,Y0,S=736,540,4
r=np.load('scratch/rgb.npy').astype(float); H=np.load('scratch/H.npy')
v=ni.gaussian_filter(r.mean(2),1.0); sat=r.max(2)-r.min(2)
sand=(v>212)&(sat<16)
paper=(np.abs(r-np.array([250,248,240])).max(2)<2); sand&=~ni.binary_opening(paper,iterations=6)
# fill shrubs, thin ledges: closing r=2.5px
def disk(k): y,x=np.ogrid[-k:k+1,-k:k+1]; return x*x+y*y<=k*k+1
c=ni.binary_closing(sand,disk(9))
c=ni.binary_opening(c,disk(6))
Hf=np.where(np.isnan(H),99,H)
st=np.maximum(np.abs(ni.sobel(ni.gaussian_filter(Hf,1),0)),np.abs(ni.sobel(ni.gaussian_filter(Hf,1),1)))/8/ (1.25/4)
sl=np.hypot(ni.gaussian_gradient_magnitude(Hf,1.5),0)/(1.25/4)
np.save('scratch/sand.npy',c)
o=(r*0.6).astype(np.uint8)
o[c]=np.array([240,225,120])*0.6+r[c]*0.4
o[sl>1.2]=o[sl>1.2]*0.3+np.array([60,90,255])*0.7
Image.fromarray(o).resize((o.shape[1]//2,o.shape[0]//2),Image.LANCZOS).save('scratch/sand.png')
