import numpy as np,json
from PIL import Image
from scipy import ndimage as ni
from shapely.geometry import shape,Point
from shapely import contains_xy
from shapely.ops import unary_union
W=unary_union([shape(f['geometry']).buffer(0) for f in json.load(open('walkable.geojson'))['features']])
cal={'A':('242-270',18.4,46.4,[(248,280,40.67),(252,280,30.87),(252,277,25.17),(248,275,20.91),(256,280,40.68)],(242,270)),
'B':('264-278',17.7,40.8,[(276,288,31.48),(280,288,40.7),(276,284,24.25),(276,292,24.15)],(264,278)),
'C':('248-318',7.9,47.8,[(252,328,29.65),(256,328,30.69),(260,328,26.42),(258,324,14.07),(258,332,13.97)],(248,318))}
SAD={'A':[(252,280),(253,280),(250,280),(248,280),(246,280),(254,280),(256,280),(248.5,276.75)],'B':[(275,288),(276,288),(274,288),(277,288),(278,288),(280,288),(272,288),(283,288),(279.75,284.75)],'C':[(260,328),(261,328),(258,328),(256,328),(254,328),(253,328),(262,328),(264,328),(258.75,324.75)]}
for k,(n,lo,hi,pts,(u0,v0)) in cal.items():
    a=np.array(Image.open(f'views/field-depth-{n}-20.png')).astype(float)[34:834,34:834].sum(2)
    a=ni.median_filter(a,9); g=a.reshape(200,4,200,4).mean((1,3))
    # calibrate luminance->height with monotone interpolation through walls: ends and known points
    r=lambda u,v:g[min(199,int((v-v0)*10)),min(199,int((u-u0)*10))]
    P=sorted([(r(u,v),h) for u,v,h in pts]+[(g.min(),lo),(g.max(),hi)]); print(k,'calib',[(round(x),y) for x,y in P])
    xs=np.array([p[0] for p in P]);ys=np.array([p[1] for p in P])
    c=np.polyfit(xs,ys,1); print(' linear fit resid',np.round(np.polyval(c,xs)-ys,1))
    H=ni.gaussian_filter(np.polyval(c,g),1.5)
    gy,gx=np.gradient(H,0.5); S=np.degrees(np.arctan(np.hypot(gx,gy)))
    yy,xx=np.mgrid[0:200,0:200]; U=u0+(xx+.5)/10; V=v0+(yy+.5)/10
    w=contains_xy(W,U,V)
    for lim in range(30,69,2):
        lab,_=ni.label(S<lim); 
        big=np.argmax(np.bincount(lab[lab>0])); m=lab==big
        print(' limit',lim,'connected ground holds',{f'{u},{v}':bool(m[int((v-v0)*10),int((u-u0)*10)]) for u,v in SAD[k]} if 'SAD' in globals() else '')
    s=10
    for u in {'A':(246,248,249,250,251,252,253,254,256),'B':(272,274,275,276,277,278,280,282,283),'C':(252,253,254,256,258,260,261,262,264)}[k]:
        i=int((u-u0)*10)
        j=slice(15,185,5)
        cv={'A':280,'B':288,'C':328}[k]; j0=int((cv-v0)*10)
        n=S[j0-50:j0+1,i];so=S[j0:j0+50,i]
        print(f' u={u} crest h {H[j0,i]:.1f}, foot n {H[j0-50,i]:.1f} s {H[min(199,j0+50),i]:.1f}; max slope n {n.max():.0f} s {so.max():.0f}; walk share n {w[j0-50:j0+1,i].mean():.2f} s {w[j0:j0+50,i].mean():.2f}; crest walk {w[j0,i]}')
    st=(S>50)&(np.abs(V-cv)<5.0)
    im=np.zeros((200,200,3),np.uint8); im[...]=np.clip((H-lo)/(hi-lo)*200+55,0,255)[...,None]
    for l,c in ((40,(255,230,0)),(45,(255,140,0)),(50,(220,0,0))): im[S>l]=c
    im[~w]=im[~w]//2
    Image.fromarray(im).resize((800,800),0).save(f'scratch/slope{k}.png')
    m=ni.label(S<50)[0]; big=np.argmax(np.bincount(m[m>0]))
    print('  crest points reached at <50:',[f'{U[j0,i]:.1f}' for i in range(200) if m[j0,i]==big])
    m=ni.label(S<45)[0]; big=np.argmax(np.bincount(m[m>0]))
    print('  at <45:',[f'{U[j0,i]:.1f}' for i in range(200) if m[j0,i]==big])
