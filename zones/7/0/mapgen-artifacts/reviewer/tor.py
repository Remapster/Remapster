import json,numpy as np
from shapely.geometry import shape,Point
from shapely.ops import unary_union
from shapely import contains_xy
from scipy import ndimage as nd
from PIL import Image
g=json.load(open('walkable.geojson'))
box=(1230,1010,1395,1190)
from shapely.geometry import box as B
polys=[(x['properties'],shape(x['geometry']).buffer(0).intersection(B(*box))) for x in g['features']]
S=4
xs=np.arange(box[0],box[2],1/S)+.5/S; ys=np.arange(box[1],box[3],1/S)+.5/S
X,Y=np.meshgrid(xs,ys)
m=np.zeros(X.shape,bool)
for p,s in polys:
    if not s.is_empty: m|=contains_xy(s,X,Y)
lab,n=nd.label(m); print('comps',n)
def at(x,y): return lab[int((y-box[1])*S),int((x-box[0])*S)]
print('top',at(1345,1090),at(1283,1090),'plain',at(1235,1090),at(1380,1100))
# geodesic BFS from plain over mask
from collections import deque
d=np.full(m.shape,-1,int); q=deque()
for i,x in enumerate(xs):
    if m[0,i]: d[0,i]=0;q.append((0,i))
    if m[-1,i]: d[-1,i]=0;q.append((m.shape[0]-1,i))
while q:
    a,b=q.popleft()
    for u,v in((a+1,b),(a-1,b),(a,b+1),(a,b-1)):
        if 0<=u<m.shape[0] and 0<=v<m.shape[1] and m[u,v] and d[u,v]<0: d[u,v]=d[a,b]+1;q.append((u,v))
dm=d/S
im=Image.open('heightmap.land.webp').crop([int(c*4) for c in (box[0],box[1],box[2],box[3])]); print(im.mode,im.size)
h=np.array(im.convert('RGB'))[:,:,0]/3-42.58
rgb=np.zeros(m.shape+(3,),np.uint8)+30
import colorsys
v=np.clip((h+25)/52,0,1)
rgb[m]=(np.stack([v*255,120*np.ones_like(v),255*(1-v)],-1))[m]
Image.fromarray(rgb).resize((m.shape[1]*2,m.shape[0]*2),0).save('scratch/tor.png')
import re
from PIL import ImageDraw
Z=8
big=Image.new('RGB',(int((box[2]-box[0])*Z),int((box[3]-box[1])*Z)))
# geodesic distance from hilltop over walkable mask, 8-connected-ish
def bfs(src,mask):
    d=np.full(mask.shape,-1,int); q=deque([src]); d[src]=0
    while q:
        a,b=q.popleft()
        for u,v in((a+1,b),(a-1,b),(a,b+1),(a,b-1)):
            if 0<=u<mask.shape[0] and 0<=v<mask.shape[1] and mask[u,v] and d[u,v]<0: d[u,v]=d[a,b]+1;q.append((u,v))
    return d
src=(int((1090-box[1])*S),int((1283-box[0])*S))
D=bfs(src,m)
import colorsys
c=np.zeros(m.shape+(3,),np.uint8)+20
t=(D/S)
hh=np.clip((h+25)/52,0,1)
c[m]=np.stack([80+170*hh,80+100*hh,230-170*hh],-1)[m]
im2=Image.fromarray(c).resize(big.size,0); dr=ImageDraw.Draw(im2)
s=open('drawing.svg').read()
for tag in re.findall(r'<(?:path|polyline|line)[^>]*>',s):
    i=re.search(r'\bid="([^"]+)"',tag)
    if not i or not i.group(1).startswith('ledge') : continue
    if 'rm-s-slope' in tag: continue
    dd=re.search(r'\sd="([^"]+)"',tag) or re.search(r'points="([^"]+)"',tag)
    if not dd: continue
    n=[float(v) for v in re.findall(r'-?\d+\.?\d*',dd.group(1))]
    p=[((x-box[0])*Z,(y-box[1])*Z) for x,y in zip(n[::2],n[1::2])]
    dr.line(p,fill=(255,230,0),width=6)
for x in range(1240,1395,20): dr.text(((x-box[0])*Z,2),str(x),fill='white')
for y in range(1020,1190,20): dr.text((2,(y-box[1])*Z),str(y),fill='white')
im2.save('scratch/tor2.png'); print(im2.size)
print('--- gaps: length px along segment walkable / total, and climb path cost')
gaps={'NE-N':((1338,1047),(1346,1033)),'N':((1319,1040),(1315,1045)),'NE':((1360,1044),(1356,1049)),'E':((1365,1069),(1363,1098)),'SE':((1365,1127),(1352,1126)),'SE2':((1356,1147),(1361,1145)),'S':((1306,1161),(1330,1167)),'SW':((1277,1169),(1285,1164)),'W':((1260,1131),(1272,1115)),'W2':((1264,1095),(1269,1092))}
for k,(p,q) in gaps.items():
    N=80; row=''; hs=[]
    for i in range(N+1):
        x=p[0]+(q[0]-p[0])*i/N; y=p[1]+(q[1]-p[1])*i/N
        a,b=int((y-box[1])*S),int((x-box[0])*S); row+='.' if m[a,b] else '#'; hs.append(round(float(h[a,b])))
    print(k,round(((p[0]-q[0])**2+(p[1]-q[1])**2)**.5,1),row,hs[::10])
# local connectivity: within a small window round each gap, does low floor (<-14) join high floor (>8)?
for k,(p,q) in gaps.items():
    x0,x1=min(p[0],q[0])-9,max(p[0],q[0])+9; y0,y1=min(p[1],q[1])-9,max(p[1],q[1])+9
    sl=np.s_[int((y0-box[1])*S):int((y1-box[1])*S),int((x0-box[0])*S):int((x1-box[0])*S)]
    # block the drawn ledges
    im3=Image.new('L',(m.shape[1],m.shape[0]));d3=ImageDraw.Draw(im3)
    for tag in re.findall(r'<path[^>]*>',s):
        i=re.search(r'\bid="([^"]+)"',tag)
        if i and i.group(1).startswith('ledge') and 'rm-s-slope' not in tag:
            n=[float(v) for v in re.findall(r'-?\d+\.?\d*',re.search(r'\sd="([^"]+)"',tag).group(1))]
            d3.line([((x-box[0])*S,(y-box[1])*S) for x,y in zip(n[::2],n[1::2])],fill=1,width=3)
    mm=(m&(np.array(im3)==0))[sl]; hh2=h[sl]; L,_=nd.label(mm)
    lo=set(np.unique(L[mm&(hh2<-13)])); hi=set(np.unique(L[mm&(hh2>6)]))
    print(k,'climbable in window' if lo&hi else 'CLOSED in window')
