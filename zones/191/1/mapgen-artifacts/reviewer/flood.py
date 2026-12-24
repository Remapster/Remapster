import json,numpy as np
from PIL import Image
from collections import deque
im=np.array(Image.open('heightmap.wadi.webp'));h=im[...,0]*0.149-13.2;ok=im[...,3]>0
P={'way_N':(1312,395),'ch_J4':(1290,470),'way_westK':(596,1310),'ch_E10':(650,1260),'way_G12':(796,1503),'ch_G12':(850,1530),'way_H9':(1054,1110),'ch_I9':(1090,1138),'way_I8':(1180,1053),'ch_J8':(1230,1075),'cross':(980,1053),'ch_H3':(1000,390),'ch_G5':(880,570),'ch_mid':(1100,690),'ch_J7':(1260,900),'ch_E7':(640,900),'ch_G7':(860,900),'ch_F8':(720,1090),'ch_G10':(900,1220),'ch_F11':(860,1400),'ch_H12':(1130,1480),'ch_J13':(1330,1600),'ch_J11':(1290,1390),'way_SG':(1360,1300),'stair14c':(775,1440),'spurH8':(982,1070),'stairW':(739,671)}
for t in (0.3,0.45,0.6,0.75,0.9):
    lab=np.zeros(h.shape,int);out={};n=0
    for k,(u,v) in P.items():
        x,y=u*2,v*2
        if not lab[y,x]:
            n+=1;lab[y,x]=n;q=deque([(y,x)])
            while q:
                a,b=q.popleft()
                for c,d in((a+1,b),(a-1,b),(a,b+1),(a,b-1)):
                    if ok[c,d] and not lab[c,d] and abs(h[c,d]-h[a,b])<=t: lab[c,d]=n;q.append((c,d))
        out.setdefault(int(lab[y,x]),[]).append(k)
    print(t,list(out.values()))
