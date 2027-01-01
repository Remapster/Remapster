import numpy as np,json
from PIL import Image
L={}
for t in('L0','L1'):
  a=np.array(Image.open(f'heightmap.{t}.webp')).astype(float);m=json.load(open(f'heightmap.{t}.json'))['height']
  h=m['min']+a[...,0]*(m['max']-m['min'])/255;h[a[...,3]==0]=np.nan;L[t]=h
for n,x0,y0,x1,y1 in[('608,1335',600,1326,618,1344),('556,1370',546,1360,566,1380),('1597,1253',1586,1244,1608,1262),('803,1782',794,1774,814,1790),('829,1766',822,1759,836,1773),('drawn wall-13',934,932,956,957),('drawn wall-10',563,1303,582,1332)]:
  for t in L:
    w=L[t][y0:y1,x0:x1]
    e=np.r_[w[0],w[-1],w[:,0],w[:,-1]]
    print(n,t,'floor %.1f'%np.nanmedian(e) if (~np.isnan(e)).any() else 'nofloor','max %.1f'%np.nanmax(w) if (~np.isnan(w)).any() else 'none')
    if t=='L0' and n[0]!='d':
      for r in w[::2]:print('   ',' '.join('%5.1f'%v if v==v else '  -  ' for v in r[::2]))
