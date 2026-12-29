import numpy as np,heapq
H=np.load('scratch/H1.npy');S=np.load('scratch/S.npy')
# minimax slope path from path floor to every hilltop cell
h0=[(1050,1000)]
INF=99;B=np.full(H.shape,INF,float);par={}
q=[(0,1050,1000)];B[1050,1000]=0
while q:
    b,y,x=heapq.heappop(q)
    if b>B[y,x]:continue
    for dy in(-1,0,1):
        for dx in(-1,0,1):
            Y,X=y+dy,x+dx
            if not(860<Y<1290 and 840<X<1310)or H[Y,X]!=H[Y,X]:continue
            nb=max(b,S[Y,X] if S[Y,X]==S[Y,X] else 90)
            if nb<B[Y,X]:B[Y,X]=nb;par[Y,X]=(y,x);heapq.heappush(q,(nb,Y,X))
np.save('scratch/B.npy',B)
for n,(x,y) in dict(middle=(940,1095),nw=(865,1060),west=(856,1200),sw=(880,1262),south=(930,1160),southE=(1030,1180),east=(1095,1060),se=(1095,1140),n=(1040,1036),nn=(970,1023),n2=(925,1023),nw2=(1050,1000),ne=(1090,900),nee=(1190,896),fareast=(1290,910),mid2=(1120,955),south2=(1230,953),arena=(1140,985),e2=(1110,1010)).items():
    p=[];c=(y,x)
    while c in par:p.append(c);c=par[c]
    cross=[(X,Y,round(H[Y,X],1)) for (Y,X) in p if S[Y,X]>B[y,x]-3]
    print(n,round(H[y,x],1),'max slope',round(B[y,x]),cross[:4],cross[-2:])
