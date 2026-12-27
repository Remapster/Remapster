import sys;sys.path.insert(0,'scratch')
from base import *
from skel import water
from shapely.geometry import LineString,Point,Polygon
z=np.load('scratch/s1.npz');B0,wm,wl=z['B'],z['wm'],z['wl'];L=np.load('scratch/faces.npy')
W=np.load('scratch/W.npy')[::2,::2]
cut=1650
free=~B0&~wl
a=np.bincount(L.ravel());w=np.bincount(L.ravel(),W.ravel());ww=np.bincount(L.ravel(),wm.ravel())
P={}
for n,x,y in [('plateau',1193,713),('plateauS',1214,1009),('terrA',1400,726),('terrA2',1342,676),('terrB',1458,785),('west',634,1130),('mesaI',1281,1231),('mesaE',703,1461),('mesaK',1407,1547),('mesaL',1490,1442),('mesaJ',1278,1574),('mesaD',570,1229),('gorgeW',957,1698),('gorgeE',1082,1563),('moundA',1026,675),('moundB',1282,613)]:
    P[L[y,x]]=n
hollow=[(831,801),(992,839),(639,995),(1407,1187)]
H4=np.load('scratch/H.npy')
drawn={i:'reached' for i in range(1,len(a)) if a[i]>=250 and w[i]/a[i]>.35 and ww[i]/a[i]<.5}
drawn.update(P)
rock=[(907,924),(787,1140)]
fill=[(1261,1168),(1383,1454),(575,1229),(578,1258),(575,1305),(553,1328),(1118,835),(1097,755),(1097,916),(1076,796),(1035,816),(1175,835),(1200,828),(1045,863),(1074,873),(1346,797)]
polys=[[(571,922),(582,916),(591,921),(600,934),(598,946),(588,953),(577,957),(571,947),(568,934)],
[(818,1122),(826,1116),(840,1114),(849,1118),(848,1131),(841,1141),(828,1143),(817,1138)],
[(1331,1296),(1340,1291),(1354,1294),(1355,1309),(1347,1322),(1335,1321),(1328,1311)],
[(1320,945),(1332,944),(1343,955),(1351,972),(1340,985),(1325,982),(1318,962)]]
def pm(ps):
    m=Image.new('L',(2048,2048));d=ImageDraw.Draw(m)
    for p in ps:d.polygon(p,fill=1)
    return np.asarray(m)>0
for x,y in rock: drawn.pop(L[y,x],None)
drawn.pop(0,None)
if __name__=='__main__':
    print({int(k):(v,int(a[k])) for k,v in drawn.items()})
    D=np.isin(L,list(drawn))
    wat=wm&~wl
    # whole areas filled: volcano, rock tops on plateaus, mesa D with its rocks
    F=pm([[(1118+107*np.cos(t),835+111*np.sin(t)) for t in np.linspace(0,6.28,40)],[(1240,1150),(1285,1135),(1290,1185),(1262,1205),(1236,1200)],[(1360,1425),(1395,1425),(1412,1465),(1400,1490),(1355,1465)],[(1325,775),(1366,775),(1366,820),(1325,820)]])
    D|=F&~wm
    G=pm([[(560,1235),(585,1228),(602,1245),(606,1290),(600,1330),(575,1348),(548,1335),(545,1310),(560,1270)]]);D|=G|pm([[(355,893),(382,896),(384,916),(366,916)]])
    # cut off: rim south of K-13, tunnels, land below the map
    D&=~pm([[(1330,1618),(1500,1618),(1520,1560),(1536,1560),(1536,1560),(1610,1590),(1610,1700),(1330,1700)]])
    D[:716,:330]=False;D[:714,1670:]=False
    yy=np.arange(2048)[:,None]*np.ones((1,2048));xx0=yy.T
    D&=~((L==L[1442,1490])&(yy>1548)&(yy>1560-(xx0-1500)*.1))
    lab=np.where(D,L,0);lab[F&D&(L!=0)&~np.isin(L,list(drawn))]=0
    xx=ni.distance_transform_edt(~(np.isin(lab,list(drawn))),return_indices=True)[1]
    LL=np.where(D,lab[xx[0],xx[1]],0);np.save('scratch/LL.npy',LL)
    R=pm(polys);D&=~R
    # second nearest different face
    d1=np.full(L.shape,1e9);d2=d1.copy()
    for i in drawn:
        d=ni.distance_transform_edt(LL!=i)
        d2=np.minimum(d2,np.maximum(d1,d));d1=np.minimum(d1,d)
    between=(d1+d2<38)
    dw=ni.distance_transform_edt(~wat)
    O=(a[L]>=250)&~D&~F&~wat&(L>0)
    sm=(L>0)&~D&~O&~wat          # small bits become barrier
    A=(~D)&~wat&~wl
    ok=A&(d1>=3)&~between
    O=O&(d1>=3)
    O=ni.binary_dilation(O,mask=ok|O,iterations=45)
    O|=R
    out=np.zeros_like(O);out[1650:,:1150]=True;out[:560,900:]=True
    D&=~out;wat=wat&~out;O|=out
    HL=pm([[(1090,1636),(1108,1636),(1125,1600),(1125,1660),(1090,1660)]])
    bar=~(D|O|wat)
    near=bar&(dw<17)&~between&(d1<16);bar&=~near
    bar&=~((dw<9)&(d1<30)&~between)
    O&=~((dw<9))
    bar&=~(ni.distance_transform_edt(~R)<9)
    bar|=(ni.binary_dilation(R)&~R)
    bar|=wl&~out
    bar[1649]|=(D|wat|bar)[1648];bar[560,900:]|=(D|wat|bar)[561,900:]
    np.savez('scratch/s2.npz',bar=bar,D=D,O=O,wat=wat,d1=d1)
    # Zhang-Suen
    I=np.pad(bar,1).astype(np.uint8)
    while True:
        n=0
        for s in (0,1):
            p=[np.roll(I,sh,(0,1)) for sh in ((1,0),(1,-1),(0,-1),(-1,-1),(-1,0),(-1,1),(0,1),(1,1))]
            c=sum(p);t=sum(((p[i]==0)&(p[(i+1)%8]==1)).astype(np.uint8) for i in range(8))
            m=(p[0]*p[2]*p[4]==0)&(p[2]*p[4]*p[6]==0) if s==0 else (p[0]*p[2]*p[6]==0)&(p[0]*p[4]*p[6]==0)
            r=(I==1)&(c>=2)&(c<=6)&(t==1)&m
            n+=r.sum();I[r]=0
        if n==0:break
    S=I[1:-1,1:-1]>0
    np.save('scratch/S.npy',S)
    im=np.full((2048,2048,3),255,np.uint8);im[D]=(225,215,170);im[wat]=(170,200,225);im[O]=(245,245,245);im[ni.binary_dilation(S)]=(90,30,10)
    Image.fromarray(im).crop((200,520,1800,1760)).save('scratch/net.png')
