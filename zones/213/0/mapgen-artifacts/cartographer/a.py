from PIL import Image, ImageDraw; import numpy as np
from scipy import ndimage as N
a=np.array(Image.open('heightmap.caves.webp')).astype(float)
X0,Y0,X1,Y1=1400,900,2800,3040
a=a[Y0:Y1,X0:X1]; m=a[...,3]>127; h=-24.2+a[...,0]*.2537
def disk(r):
    y,x=np.ogrid[-r:r+1,-r:r+1]; return x*x+y*y<=r*r
mo=N.binary_opening(m,disk(9)); mo=N.binary_closing(mo,disk(3))
l,n=N.label(mo); print('comps',[(i,int((l==i).sum()),[(s.start/2+700 if k else s.start/2+450) for k,s in enumerate(N.find_objects(l)[i-1])]) for i in range(1,n+1)])
# local floor = nan-median approx via grey closing
hh=np.where(m,h,-99); 
med=N.percentile_filter(np.where(m,h,np.nan_to_num(h)),50,size=3)
# floor reference: masked gaussian of coarse
w=N.gaussian_filter(m.astype(float),24); ref=N.gaussian_filter(np.where(m,h,0),24)/np.maximum(w,1e-3)
pit=mo&(ref-h>1.3)
pit=N.binary_opening(pit,disk(1)); pit=N.binary_closing(pit,disk(2))
l2,k=N.label(pit)
for i,s in enumerate(N.find_objects(l2),1):
    q=l2==i; A=q.sum()/4
    if A<15: continue
    print('pit',i,'px2 %.0f'%A,'yalm2 %.0f'%(A/2.56),'box',s[1].start/2+700,s[0].start/2+450,s[1].stop/2+700,s[0].stop/2+450,'depth %.1f'%(ref-h)[q].max())
np.savez('scratch/m.npz',mo=mo,pit=pit,h=h,m=m,ref=ref)
im=np.zeros(m.shape+(3,),'uint8')+255; im[m]=[255,150,150]; im[mo]=[210,200,160]; im[pit]=[60,60,200]
Image.fromarray(im).save('scratch/mask.png')
