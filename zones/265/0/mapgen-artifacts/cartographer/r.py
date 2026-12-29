import numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as N
H=np.load('scratch/H.npy');z=5
W=Image.new('RGB',(1500,1000))
import json
g=json.load(open('walkable.geojson'))
for n,(cx,cy,lo,hi) in enumerate([(1074,1143,-1,17),(1163,985,-1,17),(870,1293,15,33),(690,1040,30,48),(772,686,46,64),(676,790,46,64)]):
  x0,y0=cx-50,cy-50
  s=H[(y0-480)*4:(y0+50*2-480)*4,(x0-500)*4:(x0+100-500)*4]
  t=np.clip((s-lo)/(hi-lo),0,1);q=np.floor(t*12)/12
  rgb=np.stack([q*255,(1-abs(q-.5)*2)*255,(1-q)*255],-1).astype('u1')
  im=Image.fromarray(rgb).resize((500,500),0);d=ImageDraw.Draw(im)
  for f in g['features']:
    if f['properties']['level']==0:
      for r in f['geometry']['coordinates']: d.line([((a-x0)*z,(b-y0)*z) for a,b in r],fill='white',width=2)
  for k in range(0,100,10):
    d.text((k*5,0),str(x0+k),fill='white');d.text((0,k*5),str(y0+k),fill='white');d.line([(k*5,0),(k*5,500)],fill=(90,90,90));d.line([(0,k*5),(500,k*5)],fill=(90,90,90))
  W.paste(im,((n%3)*500,n//3*500))
W.save('scratch/r.png')
