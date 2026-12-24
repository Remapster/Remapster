import sys,json
sys.path.insert(0,'.')
import numpy as np, shapely
from shapely.geometry import LineString,shape,Polygon
from scipy import ndimage as nd
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
from PIL import Image,ImageDraw
z=np.load('scratch/h.npz');op,sl,nm=z['op'],z['sl'],z['nm']
U0,V0=400,280
fl=shape(json.load(open('scratch/floor.json')))
def path(mask,sm=3):
    dt=nd.distance_transform_edt(mask)
    ys,xs=np.nonzero(mask);idx=-np.ones(mask.shape,int);idx[ys,xs]=range(len(ys))
    I,J,W=[],[],[]
    for dy,dx in((0,1),(1,0),(1,1),(1,-1)):
        y2,x2=ys+dy,xs+dx;ok=(y2<mask.shape[0])&(x2<mask.shape[1])&(x2>=0)
        a=np.nonzero(ok)[0];b=idx[y2[a],x2[a]];k=b>=0;a,b=a[k],b[k]
        w=np.hypot(dx,dy)*(1+6/(dt[ys[a],xs[a]]+dt[ys[b],xs[b]])**2*4)
        I+=[a];J+=[b];W+=[w]
    I,J,W=map(np.concatenate,(I,J,W));n=len(ys)
    G=coo_matrix((W,(I,J)),(n,n)).tocsr()
    d=dijkstra(G,False,0);a=np.argmax(np.where(np.isfinite(d),d,-1))
    d,p=dijkstra(G,False,a,return_predecessors=True);b=np.argmax(np.where(np.isfinite(d),d,-1))
    o=[b]
    while o[-1]!=a:o.append(p[o[-1]])
    P=np.c_[xs[o],ys[o]].astype(float)
    if len(P)>8:
        Q=nd.gaussian_filter1d(P,sm,axis=0,mode='nearest');Q[0],Q[-1]=P[0],P[-1];P=Q
    return P/2+[U0,V0]+.25
def H(x,y):
    return op[int(np.clip((y-V0)*2,0,op.shape[0]-1)),int(np.clip((x-U0)*2,0,op.shape[1]-1))]
if __name__=='__main__':
    m=shapely.contains_xy(fl,*np.meshgrid(U0+np.arange(op.shape[1])/2+.25,V0+np.arange(op.shape[0])/2+.25)) if 0 else None
    from shapely import prepare
    import measure as M
    im=Image.new('L',(op.shape[1],op.shape[0]));d=ImageDraw.Draw(im)
    d.polygon([((x-U0)*2,(y-V0)*2) for x,y in fl.exterior.coords],fill=1)
    for i in fl.interiors:
        if Polygon(i).area>3000:d.polygon([((x-U0)*2,(y-V0)*2) for x,y in i.coords],fill=0)
    fm=np.array(im)>0
    np.save('scratch/fm.npy',fm)
    # ledges
    st=(sl>0.55)&nd.binary_erosion(fm,iterations=3)
    st=nd.binary_dilation(st,iterations=1)
    lab,n=nd.label(st,np.ones((3,3)));out=[]
    for i,o in enumerate(nd.find_objects(lab),1):
        mk=np.pad(lab[o]==i,2)
        if mk.sum()<200:continue
        P=path(mk);P=P-[U0,V0]+[U0+o[1].start/2-1,V0+o[0].start/2-1]
        L=LineString(P)
        if L.length<18:continue
        c=[]
        for t in np.linspace(.1,.9,9):
            a,b=L.interpolate(t,True),L.interpolate(min(1,t+.02),True)
            dx,dy=b.x-a.x,b.y-a.y;l=np.hypot(dx,dy) or 1;nx,ny=-dy/l*6,dx/l*6
            c.append(H(a.x+nx,a.y+ny)-H(a.x-nx,a.y-ny))
        s=L.simplify(1.6)
        out.append(('L%d'%len(out),L,s,'ledge'));print(out[-1][0],round(L.length),'drop %.1f'%np.median(c),[tuple(map(round,p)) for p in s.coords])
    # south-falling gentle slopes
    s2=nd.gaussian_filter(np.where(nm,0,op),4);gy,gx=np.gradient(s2);gy*=1.6;gx*=1.6;q=np.hypot(gx,gy)
    sel=(q>.2)&(-gy>.8*q)&nd.binary_erosion(fm,iterations=16)&(q<.7)
    sel=nd.binary_opening(sel,iterations=2);lab,n=nd.label(sel)
    for i,o in enumerate(nd.find_objects(lab),1):
        k=lab[o]==i;w=(o[1].stop-o[1].start)/2
        hh=op[o][k];
        if w>18:print('S',[o[1].start/2+U0,o[0].start/2+V0,o[1].stop/2+U0,o[0].stop/2+V0],'range %.1f'%(np.percentile(hh,97)-np.percentile(hh,3)),'maxslope %.2f'%q[o][k].max())
    import pickle;pickle.dump(out,open('scratch/led.pkl','wb'))
