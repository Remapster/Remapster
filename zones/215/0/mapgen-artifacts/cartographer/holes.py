from lib import *
E=els()
W={}
for a in E:
    if a['data-layer']=='walls':
        for p,c in a['subs']:
            if c or p[0]==p[-1]: W[a['id']]=shapely.Polygon(p)
for name,B,fid in(('west',(555,780,910,1265),'floor-100'),('east',(1075,880,1500,1325),'floor-200')):
    a=[a for a in E if a['id']==fid][0]
    z=np.load(f'scratch/{name}.npz');h=z['h'];D=z['D']
    # drawn ground heights
    print(name)
    for p,_ in a['subs'][1:]:
        g=shapely.Polygon(p).buffer(0)
        if g.area>12000: continue
        m=rast(g,B); 
        if not m.any():continue
        ring=ndi.binary_dilation(m,iterations=8)&D&np.isfinite(h)
        r=np.nanmedian(h[ring]) if ring.any() else np.nan
        x=h[m]; f=np.isfinite(x); d=x[f]-r
        ids=[i for i,w in W.items() if w.is_valid and w.intersection(g).area>.6*max(w.area,g.area)]
        c=g.centroid
        hi=np.percentile(d,95) if f.any() else 0
        if hi<1.6 or f.mean()>.85 or f.mean()<.05: print('  (%.0f,%.0f) area %.0f data %.0f%% rise med %.1f p95 %.1f max %.1f'%(c.x,c.y,g.area,100*f.mean(),np.median(d) if f.any() else 0,hi,d.max() if f.any() else 0),ids)
    print(' drawn floor, data none or raised:')
    rmin=ndi.percentile_filter(np.where(np.isfinite(h),h,99)[::4,::4],20,size=25)
    base=np.kron(np.where(rmin>50,np.nan,rmin),np.ones((4,4)))[:h.shape[0],:h.shape[1]]
    up=D&(~np.isfinite(h)|(h-base>2.0))
    up=ndi.binary_opening(up,np.ones((5,5)))
    for q in comps(up,B,60)[0][:40]:
        s=q[5];print('   %.1f (%.0f,%.0f)-(%.0f,%.0f)'%q[:5])
