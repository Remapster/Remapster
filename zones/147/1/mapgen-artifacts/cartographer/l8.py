from PIL import Image;import numpy as np,json
im=np.array(Image.open("heightmap.L0.webp").convert("RGBA")).astype(float)
s=json.load(open("heightmap.L0.json"))['height'];h=s['min']+im[...,0]/255*(s['max']-s['min'])
# the same way on all four stairways (turned/mirrored as in r1)
T={"L8":lambda x,y:(x,y),"F8":lambda x,y:(1792-y,2432-x),}
for x in (1474,1477,1480): print(x,[(y/2,round(float(h[y,x*2]),1)) for y in range(2070,2106,2)])
