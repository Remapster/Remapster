from lib import *
B=(1235,1015,1395,1195)
z=np.load('scratch/tor.npz');T,G,h,h1=z['T'],z['G'],z['h'],z['h1']
M=np.isfinite(h)|np.isfinite(h1);D=T|G
hh=np.where(np.isfinite(h),h,h1)
yy,xx=np.mgrid[0:h.shape[0],0:h.shape[1]];X=B[0]+(xx+.5)/4;Y=B[1]+(yy+.5)/4
tor=(X>1249)&(X<1378)&(Y>1026)&(Y<1182)&(np.isfinite(hh)|D)
top=(X>1286)&(X<1338)&(Y>1060)&(Y<1146)
k=np.ones((3,3))
A=ndi.binary_opening(M&~D&tor&~top,k);R=ndi.binary_opening(D&~M&tor&~top,k)
print('add %.0f remove %.0f px2'%(A.sum()/16,R.sum()/16))
for n,m in(('ADD',A),('DEL',R)):
    r,lab=comps(m,B,14)
    for q in r[:60]:
        c=lab==q[6];hs=hh[c];hs=hs[np.isfinite(hs)]
        rim=ndi.binary_dilation(c,k)&D&~c&np.isfinite(hh)
        print(n,'%.1f (%.0f,%.0f)-(%.0f,%.0f)'%q[:5],'h %.1f..%.1f'%(hs.min(),hs.max()) if len(hs) else '', 'touches %d'%rim.sum(), 'rim %.1f..%.1f'%(hh[rim].min(),hh[rim].max()) if rim.any() else '')
np.savez('scratch/tor2.npz',A=A,R=R)
sys.path.insert(0,'scratch')
from pan import panel
for i,b in enumerate([(1250,1024,1314,1060),(1312,1024,1376,1060),(1250,1050,1286,1106),(1250,1100,1286,1156),(1344,1050,1380,1106),(1344,1100,1380,1156),(1250,1144,1314,1182),(1312,1144,1376,1182)]):
    lo,hi=-21,14
    P=panel(b,24,lo,hi)
    P.save(f'views/tor{i}.png')
