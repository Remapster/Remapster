import numpy as np
from PIL import Image
from scipy import ndimage as nd
a=np.asarray(Image.open('gamemap.webp').convert('RGBA')).astype(float)[...,:3]
Image.fromarray(a.astype('uint8')).resize((1536,1536),3).save('scratch/rgb.png')
br=a[...,2]-a[...,0]            # bluish = water
br=nd.median_filter(br,3)
L=a.mean(2); d=nd.gaussian_filter(L,4)-L   # dark lines
def n(x,lo,hi): return (np.clip((x-lo)/(hi-lo),0,1)*255).astype('uint8')
print(np.percentile(br,[2,20,50,80,98]))
Image.fromarray(n(br,*np.percentile(br,[2,98]))).resize((1536,1536),3).save('scratch/br.png')
Image.fromarray(n(d,0,25)).resize((1536,1536),3).save('scratch/dark.png')
