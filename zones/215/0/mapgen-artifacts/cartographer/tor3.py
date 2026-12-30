from lib import *
B=(1235,1015,1395,1195)
z=np.load('scratch/tor.npz');h,h1=z['h'],z['h1']
E=[a for a in els() if a['data-layer']=='floor-L0'and a['id']!='floor-100' and poly(a).intersects(shapely.box(*B))]
P=np.zeros(h.shape,int)
for a in E:P[rast(poly(a),B)&(P==0)]=int(a['id'][6:])
L=measure.floors(h,1.0)
ids=np.unique(L[L>=0]);n=np.bincount(L[L>=0])
g=np.bincount(L[(P==200)&(L>=0)]).argmax()
print('ground comp',g,n[g]/16)
yy,xx=np.mgrid[0:h.shape[0],0:h.shape[1]];X=B[0]+(xx+.5)/4;Y=B[1]+(yy+.5)/4
tor=(X>1249)&(X<1378)&(Y>1024)&(Y<1182)
for i in np.argsort(-n):
    m=(L==i)&tor
    if n[i]<24 or not m.any():continue
    c=np.bincount(P[m]);t=[(k,round(c[k]/16,1)) for k in np.argsort(-c) if c[k]>5]
    print('comp',i,'%.1f px2'%(n[i]/16),'(%.0f,%.0f)-(%.0f,%.0f)'%(X[m].min(),Y[m].min(),X[m].max(),Y[m].max()),'h %.1f..%.1f'%(h[m].min(),h[m].max()),t)
