import sys;sys.path.insert(0,'scratch')
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(open('scratch/tor.py').read())
im=np.array(Image.open('views/texture.land-1246-1022-1384-1184-x9.png').convert('RGB')).astype(int)
g=im[...,1]-im[...,0]; b=im[...,1]-im[...,2]
bone=(g>-14)&(b>25)&(im[...,1]>105)
bone=nd.binary_closing(bone,np.ones((9,9)));bone=nd.binary_opening(bone,np.ones((6,6)))
T=nd.zoom(bone.astype(float),4/9,order=1)[:648,:552]>.5
print(T.sum()/16)
for t in own:
    o=dn(own[t])>.5;k=o&T[:o.shape[0],:o.shape[1]]
    if k.sum()/16>.7:
        ys,xs=np.where(k);print(t,k.sum()/16,'of',o.sum()/16,(u(xs.min()),v(ys.min()),u(xs.max()),v(ys.max())),np.nanpercentile(top[k],[0,25,50,75,100]))
