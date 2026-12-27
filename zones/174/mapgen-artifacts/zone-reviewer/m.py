import glob,re
from PIL import Image,ImageDraw
import numpy as np
fs=sorted(glob.glob('maps/*/views/view_*.png'))
W=Image.new('RGB',(2100,1600))
for i,f in enumerate(fs):
    im=Image.open(f).convert('RGB').resize((690,517)); ImageDraw.Draw(im).text((5,5),f[5:],fill='red',font_size=18); W.paste(im,(i%3*700,i//3*525))
W.save('scratch/views.png')
for m in (1,2,15,16):
    s=open(f'maps/{m}/map.svg').read()
    i=s.index('<g id="tone"'); print(m,re.sub(r' d="[^"]*"',lambda k:f' d[{len(k[0])}]',s[i:i+200000])[:900])
    im=np.array(Image.open(f'maps/{m}/heightmap.tunnel.webp')); print(im.shape,im.dtype)
    import json; j=json.load(open(f'maps/{m}/heightmap.tunnel.json')); print({k:v for k,v in j.items() if k!='notfloor'})
