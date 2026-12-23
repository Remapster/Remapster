from PIL import Image
import numpy as np
from collections import deque
im=np.array(Image.open('views/floorplan-820-820-1420-1220-x3.png').convert('RGB')).astype(int)
print(np.unique(im.reshape(-1,3),axis=0,return_counts=True)[1].size)
P=lambda x,y:(int((y-820)*3),int((x-820)*3))
floor=im[P(864,992)]; print('floor',floor,'paper',im[P(1200,1000)],'pit',im[P(1060,1020)],'dash mid')
wall=im.sum(2)<330
# pit = hall disc minus ledge polygons, blocked by flooding from the pit itself
def flood(s,block):
    seen=np.zeros(block.shape,bool);prev={};q=deque([s]);seen[s]=1
    while q:
        c=q.popleft()
        for d in((1,0),(-1,0),(0,1),(0,-1)):
            n=(c[0]+d[0],c[1]+d[1])
            if 0<=n[0]<block.shape[0] and 0<=n[1]<block.shape[1] and not seen[n] and not block[n]: seen[n]=1;prev[n]=c;q.append(n)
    return seen,prev
solid=wall
s,prev=flood(P(1300,895),solid)
for n,p in dict(lift=(1024,1024),pit=(1060,1020),paper=(1200,1000),S=(992,1120),W=(864,992),NEledge=(1055,975),NWledge=(975,990)).items(): print(n,s[P(*p)])
c=P(1024,1024);path=[]
while c in prev: path.append(c);c=prev[c]
path=path[::-1]
print([(round(820+x/3),round(820+y/3)) for y,x in path[::90]])
