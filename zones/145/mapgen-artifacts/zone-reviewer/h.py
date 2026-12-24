from PIL import Image
import numpy as np
S={15:('caves',-26.55,.14706,[(850,840,1080,940)]),1:('ground',-16.15,.16863,[(1050,905,1130,955),(935,965,1005,1015),(850,1040,880,1060)])}
for m,(n,lo,st,bs) in S.items():
  a=np.array(Image.open(f'maps/{m}/heightmap.{n}.webp')).astype(float)
  h=lo+a[...,0]*st; h[a[...,3]<255]=np.nan
  print(m,'check',h[2*925,2*935] if m==15 else h[2*915,2*1078])
  for x0,y0,x1,y1 in bs:
    s=h[2*y0:2*y1,2*x0:2*x1]; k=5  # 2.5px=1.6 yalm
    out=[]
    for dy,dx in((0,k),(k,0),(k,k),(k,-k)):
      b=np.roll(s,(-dy,-dx),(0,1)); d=abs(b-s)
      d[-k:]=np.nan; d[:,-k:]=np.nan; d[:,:k]=np.nan; out.append(d)
    d=np.nanmax(np.array(out),0)
    # 8px blocks max
    print((x0,y0,x1,y1))
    for y in range(0,d.shape[0]-7,8): print(y0+y//2,' '.join('%4.1f'%np.nanmax(d[y:y+8,x:x+8]) if np.isfinite(d[y:y+8,x:x+8]).any() else '   .' for x in range(0,d.shape[1]-7,8)))
