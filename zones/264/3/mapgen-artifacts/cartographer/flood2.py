import numpy as np,heapq
from PIL import Image,ImageDraw
H=np.load('scratch/H1.npy');S=np.load('scratch/S.npy')
def flood(blocks,src=(1050,1000)):
    B=np.full(H.shape,99.);par={};q=[(0,)+src];B[src]=0
    bl=np.zeros(H.shape,bool)
    for x0,y0,x1,y1 in blocks:bl[y0:y1,x0:x1]=1
    while q:
        b,y,x=heapq.heappop(q)
        if b>B[y,x]:continue
        for dy in(-1,0,1):
            for dx in(-1,0,1):
                Y,X=y+dy,x+dx
                if not(886<Y<1280 and 848<X<1304)or H[Y,X]!=H[Y,X] or bl[Y,X]:continue
                if not dx and not dy:continue
                st=np.degrees(np.arctan(abs(H[Y,X]-H[y,x])/(.625*np.hypot(dx,dy))))
                nb=max(b,S[Y,X] if S[Y,X]==S[Y,X] else 90,st*.9)
                if nb<B[Y,X]:B[Y,X]=nb;par[Y,X]=(y,x);heapq.heappush(q,(nb,Y,X))
    return B,par
T=dict(middle=(955,1085),nw=(866,1055),west=(855,1200),sw=(886,1262),south=(925,1150),south2=(925,1206),southE=(1030,1178),east=(1095,1072),se=(1095,1142),n=(1040,1022),nn=(970,1021),n2=(910,1021),nw2=(1050,1000),ne=(1080,905),nee=(1158,896),nee2=(1190,893),fareast=(1290,920),mid=(1120,942),mid2=(1140,960),smid=(1230,954),e2=(1110,1012))
bl=[]
known=dict(w1=(966,1108,994,1126),w2=(1040,1094,1072,1112),w3=(1122,890,1134,920))
def rep(bl):
    B,par=flood(bl)
    for n,(x,y) in T.items():
        c=(y,x);foot=None;p=[]
        while c in par:p.append(c);c=par[c]
        worst=max(p,key=lambda q:S[q]) if p else None
        # last leaving of path height toward origin
        f=[q for q in p if H[q]>2.8]
        print('%8s h%.1f max %d worst at %s foot %s'%(n,H[y,x],B[y,x],worst and worst[::-1],f[-1][::-1] if f else None))
rep([]);print();rep(list(known.values()))
