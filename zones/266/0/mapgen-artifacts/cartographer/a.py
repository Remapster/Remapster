import sys;sys.path.insert(0,'scratch')
from base import *
print(np.asarray(Image.open('heightmap.ravine.webp'))[2400,1600:1610], )
h=load('ravine');print(h[1692,1972],h[2496,3082],h[2658,1030]) #homepoint 
W=walk();np.save('scratch/W.npy',W);np.save('scratch/H.npy',h)
g=ni.generic_gradient_magnitude(np.nan_to_num(h,nan=-99),ni.sobel)/8*3.2
im=np.zeros((4096,4096,3),np.uint8)+240
im[W]=(150,210,150)
im[g>1.0]=im[g>1.0]//2
im[g>1.6]=(120,40,20)
im[np.isnan(h)]=255
Image.fromarray(im[1100:3500,400:3600]).resize((1600,1200),Image.BOX).save('scratch/slope.png')
