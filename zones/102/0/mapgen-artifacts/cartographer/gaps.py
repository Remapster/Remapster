import sys;sys.path.insert(0,'scratch')
from base import *
a=np.asarray(Image.open('heightmap.plateau.webp'))[:,:,0].astype(float)*.6059-80.5
def prof(x,y,nx,ny):
    t=np.arange(-5,5.01,.25); v=np.array([a[int((y+ny*k)*4),int((x+nx*k)*4)] for k in t])
    k=8 # 2px = 2.5 yalm
    d=np.abs(v[k:]-v[:-k]); return d.max()
L=[(e.get('id')[6:],s) for e,s in lines() if e.get('data-trace')=='plateau']
ids='84c0d 31231 7bcef 537f4 2a49e fb0a2 67660 afa7d 44d5b 25f94 a23ac a8aff 4c4fc 4a943 3a3d2 ed209 21a2f cf636 ee2ab dd5e1 121da 4f1eb 51f62 f8111 13c0d 7b3e7 85791 2b204 0b31e cabbc 47db0 c57a4 c9717 4b39c ae128 c8264 2fe15 14f45 d70d1 b99a6 901f9 24214 2da80 73135 ec92f bcce2 a019e c9bba 1d561 d4c01 dd7b3 bd7c9 1178f f7159 bdc05 6dbb7 d84a2 36e71 8f8e2 b4ea8 83707 599f0 4f9d4 a9421 edf9b 75c07 322de bbfd1 0554a 3abe3 317de 4e05e 0a6ca 6d17f 6fe06 aa4ee 13d34 6bdb3 df035 9ca9b 865c9 2f312 c6e80 1f01f 04eb6 3fbb9'.split()
S={k:s for k,s in L if k in ids}
print([i for i in ids if i not in S])
import math
for i,k in enumerate(ids):
    for j in ids[i+1:]:
        if k not in S or j not in S: continue
        b=min(((math.dist(p,q),p,q) for p in (S[k][0],S[k][-1]) for q in (S[j][0],S[j][-1])))
        if b[0]<34:
            D,p,q=b; nx,ny=(-(q[1]-p[1])/D,(q[0]-p[0])/D) if D else (1,0)
            v=[prof(p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t,nx,ny) for t in np.linspace(.1,.9,7)]
            print(k,j,'%.0f'%D,p,q,' '.join('%.1f'%x for x in v))
print('ENDS')
for n,p,q in (('4b39c',(1241,728),(1240,723)),('0b31e',(839,935),(845,937)),('cabbc',(984,965),(979,965)),('865c9',(1497,1240),(1496,1235)),('6bdb3',(857,1336),(856,1331)),('3a3d2',(413,709),(404,707)),('84c0d',(453,541),(452,531)),('ed209',(763,669),(764,661)),('aa4ee',(919,1274),(915,1274)),('0a6ca',(1091,1243),(1100,1243)),('c9717',(1051,995),(1052,1004)),('8f8e2',(773,1123),(773,1132)),('c9bba',(1523,807),(1548,812)),('a9421',(632,1189),(627,1189)),('9ca9b',(891,1411),(890,1420)),('3fbb9',(1433,1399),(1431,1421)),('322de',(699,1246),(714,1250))):
    D=math.dist(p,q); nx,ny=-(q[1]-p[1])/D,(q[0]-p[0])/D
    print(n,'%.0f'%D,' '.join('%.1f'%prof(p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t,nx,ny) for t in np.linspace(0,1,7)))
print('SCAN')
l=LineString([(857,1331),(857,1336),(861,1355),(859,1362),(856,1362),(857,1367),(860,1377),(860,1379),(875,1387),(884,1395),(889,1400),(891,1411),(890,1420)])
for d in np.arange(0,l.length,2):
    p=l.interpolate(d);q=l.interpolate(d+1);r=math.dist(p.coords[0],q.coords[0]) or 1
    nx,ny=-(q.y-p.y)/r,(q.x-p.x)/r
    print('%d,%d:%.1f'%(p.x,p.y,min(prof(p.x,p.y,nx,ny),prof(p.x,p.y,1,0),prof(p.x,p.y,0,1)) if 0 else prof(p.x,p.y,nx,ny)),end=' ')
