import sys;sys.path.insert(0,'scratch')
from lib import *
from shapely.geometry import shape
B=(1240,1014,1388,1188)
h=measure.floor_heights('land',*B)[0]
W=[(f['properties'],shape(f['geometry'])) for f in json.load(open('walkable.geojson'))['features']]
W=[(p,g) for p,g in W if g.intersects(shapely.box(*B))]
w=np.zeros(h.shape,bool)
for p,g in W: w|=rast(g,B)
E=[a for a in els() if a['id'].startswith('floor') and a['data-layer']=='floor-L0' and poly(a).intersects(shapely.box(*B))]
P=np.zeros(h.shape,int);ov=0
for a in E:
    m=rast(poly(a),B);ov+=(m&(P>0)).sum();P[m&(P==0)]=int(a['id'][6:])
D=P>0
f=np.isfinite(h)
if __name__=='__main__':
    print('overlap px2',ov/16)
    for n,m in dict(finite=f,walk=w,drawn=D,f_and_w=f&w,w_notf=w&~f,f_notw=f&~w,D_notw=D&~w,D_notf=D&~f,w_notD=w&~D,f_notD=f&~D).items(): print(n,m.sum()/16)
    gx,gy=np.gradient(np.where(f,h,np.nan)*1.0); 
    print('steps',np.nanpercentile(np.hypot(gx,gy),[50,90,99]))
    im=np.full(h.shape+(3,),70,np.uint8)
    im[D&w]=(120,190,120);im[w&~D]=(230,30,30);im[D&~w]=(40,80,255);im[f&~w&~D]=(150,120,60)
    Image.fromarray(im).resize((im.shape[1]*3,im.shape[0]*3),0).save('views/diff0.png')
