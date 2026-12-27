from PIL import Image
import numpy as np
im=np.array(Image.open('heightmap.desert.webp'))[770*4:1010*4,840*4:1080*4]
h=im[...,0]*25./255-10.15
import colorsys
v=(h+1)/16
rgb=np.stack([np.clip(v*255,0,255)]*3,-1)
# contour bands
rgb[...,2]*=(np.floor(h/2)%2)*.6+.4
rgb[h>=14.8]=(255,60,60); rgb[im[...,3]==0]=(0,0,200)
Image.fromarray(rgb.astype('u1')).save('scratch/rock.png')
