import sys;sys.path.insert(0,'scratch')
exec(open('scratch/tor.py').read())
print(top.shape,Fd.shape, len(tid), F.sum()[path])
gy=np.abs(np.diff(top,axis=0));gx=np.abs(np.diff(top,axis=1))
# steps over 1 px (4 samples)
def step(n):
    s=np.zeros(top.shape)
    a=np.abs(top[n:]-top[:-n]);b=np.abs(top[:,n:]-top[:,:-n])
    h=n//2
    s[h:h+a.shape[0]]=np.fmax(s[h:h+a.shape[0]],np.nan_to_num(a));s[:,h:h+b.shape[1]]=np.fmax(s[:,h:h+b.shape[1]],np.nan_to_num(b))
    return s
s2=step(2)
ink=nd.distance_transform_edt(Cd<.2)/4
rockd=nd.distance_transform_edt(Rd<.2)/4
print('A steps >1.3 in 0.5px on drawn floor/ground edge, no line or rock in .6px')
torzone=nd.binary_dilation(Fd>.5,iterations=4)
comps((s2>1.3)&torzone&(ink>.6)&(rockd>.6),.4,lambda sl,k:f"h {np.nanmin(top[sl][k]):.1f}..{np.nanmax(top[sl][k]):.1f} step {s2[sl][k].max():.1f}")
flat=(s2<.5)&f4
print('B flat data not drawn floor/ground, in rock')
comps(nd.binary_opening(flat&(Rd>.8)&(Fd<.1),np.ones((3,3))),1.0,lambda sl,k:f"h {np.nanmin(top[sl][k]):.1f}..{np.nanmax(top[sl][k]):.1f}")
print('C drawn floor (not top) that is steep in the data')
comps(nd.binary_opening((s2>1.3)&(Fd>.8),np.ones((2,2))),1.0,lambda sl,k:f"h {np.nanmin(top[sl][k]):.1f}..{np.nanmax(top[sl][k]):.1f}")
print('D cliff ink with no step near')
smax=nd.maximum_filter(s2,7);nf=nd.minimum_filter(f4.astype(int),5)
comps((Cd>.4)&(smax<.6)&(nf>0),.3,lambda sl,k:f"h {np.nanmin(top[sl][k]):.1f}..{np.nanmax(top[sl][k]):.1f}")
