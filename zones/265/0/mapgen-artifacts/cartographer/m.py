import json,numpy as np
from scipy import ndimage as N
from PIL import Image,ImageDraw
H=np.load('scratch/H.npy');x0,y0=500,480
G=np.where(np.isfinite(H),H,-99)
# cracks: below local terrace height
base=N.percentile_filter(G[::2,::2],70,size=33)
base=np.kron(base,np.ones((2,2)))
d=base-G
im=Image.new('RGB',(G.shape[1],G.shape[0]),'white')
rgb=np.zeros(G.shape+(3,),'u1')+255
rgb[d>1.5]=(255,200,120);rgb[d>3]=(220,60,0);rgb[d>6]=(80,0,0)
rgb[~np.isfinite(H)]=(200,200,255)
Image.fromarray(rgb).save("scratch/cr_full.png")
