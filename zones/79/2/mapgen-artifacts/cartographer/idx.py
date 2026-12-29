import numpy as np
from PIL import Image
from scipy import ndimage as nd
a=np.asarray(Image.open('gamemap.webp').convert('RGB')).astype(float)
R,G,B=[nd.gaussian_filter(a[...,i],.7) for i in range(3)]
w=(G+B)/2-R   # water index: higher = bluer
d=R+G+B
print(np.percentile(w,[1,10,25,50,75,90,99]))
def sc(x,lo,hi): return (np.clip((x-lo)/(hi-lo),0,1)*255).astype('uint8')
Image.fromarray(sc(w,-45,-5)).resize((1536,1536),0).save('scratch/w.png')
bg=nd.gaussian_filter(R,5); red=(R-B)-(nd.gaussian_filter(R-B,4)); dk=nd.gaussian_filter(d,3)-d
Image.fromarray(sc(dk,-5,50)).resize((1536,1536),0).save('scratch/d.png')
try:
  import skimage;print('ski',skimage.__version__)
except Exception as e:print(e)
