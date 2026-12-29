import numpy as np, json
from PIL import Image,ImageDraw
from scipy.ndimage import gaussian_filter,label,zoom
a=np.asarray(Image.open('gamemap.webp').convert('RGB')).astype(float)
v=a[...,0]-a[...,2]            # yellow land high, blue-grey sea low
v=gaussian_filter(v,1.2)
for x,y in((250,215),(200,240),(420,400),(300,150),(300,200),(60,400),(460,180),(120,230),(140,20),(385,250),(30,20)): print((x,y),a[y,x],round(v[y,x]))
print(np.percentile(v[20:490,20:490],[5,20,40,60,80,95]))
m=Image.fromarray(np.clip((v-20)*4,0,255).astype('uint8')).resize((1536,1536),3); m.save('scratch/sea.png')
Image.open('gamemap.webp').convert('RGB').resize((1536,1536),3).save('scratch/gm.png')
