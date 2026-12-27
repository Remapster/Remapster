from PIL import Image
import numpy as np
a=np.array(Image.open('scratch/cov0.png').convert('RGB')).astype(int);b=np.array(Image.open('scratch/cov_try.png').convert('RGB')).astype(int)
def green(x): return (x[...,1]>150)&(x[...,0]<90)&(x[...,2]<110)
m=green(a)&~green(b)
o=np.array(Image.open('scratch/cov0.png').convert('RGB'));o[m]=(255,0,255)
print(m.sum()/(1600/225)**2,'m.u.2 lost')
Image.fromarray(o).save('views/lost.png')
