from t0 import *
E0={a['id']:poly(a) for a in els('scratch/before.svg')}
for a in E:
    i=a['id']
    if i not in ('floor-%d'%k for k in (314,401,402,405,407,410,456,457,460)):continue
    g=poly(a).buffer(-.12);m=rast(g,B);o=[]
    old=rast(E0[i],B) if i in E0 else np.zeros(m.shape,bool)
    for ax in(0,1):
        d=np.abs(np.diff(h,axis=ax));p=m[1:]&m[:-1] if ax==0 else m[:,1:]&m[:,:-1]
        for y,x in zip(*np.nonzero(p&(d>1.0))):o.append((B[0]+x/4,B[1]+y/4,round(float(d[y,x]),1),'old' if old[y,x] else 'new'))
    v=h[m];print(i,'h %.1f..%.1f'%(np.nanmin(v),np.nanmax(v)),'steps inside',len(o),o[:40])
