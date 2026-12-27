import json,numpy as np,sys
from PIL import Image,ImageDraw
from scipy import ndimage as nd
from shapely.geometry import shape,Polygon,box
X0,Y0,X1,Y1=440,640,1620,1480; K=2
W,H=(X1-X0)*K,(Y1-Y0)*K
j=json.load(open('heightmap.fort.json'))['height']
a=np.asarray(Image.open('heightmap.fort.webp').convert('RGBA'))[Y0*K:Y1*K,X0*K:X1*K]
h=j['min']+a[...,0]/255*(j['max']-j['min']); h[a[...,3]==0]=np.nan
hz=np.nan_to_num(h,nan=30.)
def ras(g):
    im=Image.new('L',(W,H));d=ImageDraw.Draw(im)
    for p in (g.geoms if hasattr(g,'geoms') else [g]):
        d.polygon([((x-X0)*K,(y-Y0)*K) for x,y in p.exterior.coords],fill=1)
        for r in p.interiors: d.polygon([((x-X0)*K,(y-Y0)*K) for x,y in r.coords],fill=0)
    return np.asarray(im).astype(bool)
P={f['properties']['piece']:shape(f['geometry']).buffer(0) for f in json.load(open('walkable.geojson'))['features'] if f['properties'].get('kind')=='walkable'}
def comp(m,seeds):
    l,n=nd.label(m); o=np.zeros_like(m)
    for x,y in seeds:
        k=l[(y-Y0)*K,(x-X0)*K]
        if k: o|=l==k
        else: print('seed miss',x,y,hz[(y-Y0)*K,(x-X0)*K])
    return o
def disk(r):
    r=int(r*K);y,x=np.ogrid[-r:r+1,-r:r+1];return x*x+y*y<=r*r
opn=lambda m,r:nd.binary_opening(m,disk(r)); cls=lambda m,r:nd.binary_closing(m,disk(r))
main=ras(P[0])|ras(P[1])|ras(P[4]); terr=ras(P[2]); top=ras(P[3])
near=ras(P[7])|ras(P[6])
# low river bed
bx=lambda *b:ras(box(*b))
arena=bx(1190,925,1380,1056)
low=(hz<-2.6)&(hz>-5.2)&~main&~terr&~top&~arena
bridges=bx(1036,855,1080,867)|bx(792,1038,808,1072)|bx(1096,1052,1140,1060)|bx(1166,1241,1206,1251)
river=low
allb=np.zeros((H,W),bool)
for k,p in P.items():
    if k not in(0,1,2,3,4,5,35,38,42,50): allb|=ras(p)
ch=comp(cls((low|allb)|(bridges&~arena&False),1.5),[(1057,830),(1057,900),(1057,1090+30),(1200,1306),(1250,1395),(660,1055),(540,1030),(900,1055),(1125,1075)])
well={}
for n,b in {'n':(1118,712,1146,758),'w':(586,990,632,1014),'s':(976,1224,1014,1250),'e':(1564,1104,1592,1140),'r':(1236,1434,1266,1462)}.items():
    m=(hz<-4.8)&bx(*b); l,c=nd.label(m); s=nd.sum(m,l,range(1,c+1)); well[n]=l==1+int(np.argmax(s)); print(n,c,s.max()/4)
pond=(hz<-4.6)&bx(1224,964,1332,1046)|ras(P[5])|ras(P[42])|ras(P[50])
pond=opn(cls(pond,3),1.5)
np.savez_compressed('scratch/lab.npz',h=hz,main=main,terr=terr,top=top,ch=ch,allb=allb,pond=pond,**{'well_'+k:v for k,v in well.items()})
im=np.zeros((H,W,3),np.uint8)+255
for m,c in((ch,(90,120,200)),(main,(230,200,130)),(terr,(200,230,130)),(top,(250,140,80)),(allb&~main&~terr,(150,150,90)),(pond,(60,60,160))): im[m]=c
for m in well.values(): im[m]=(20,20,90)
Image.fromarray(im).resize((W*3//4,H*3//4)).save('scratch/lab.png')
