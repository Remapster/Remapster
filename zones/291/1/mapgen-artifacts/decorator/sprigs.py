# finds the small bamboo sprigs of the game map; writes scratch/sprigs.json in data px (game map minus 6,5)
import numpy as np, json
from PIL import Image, ImageDraw
from scipy.ndimage import gaussian_filter, maximum_filter
im=Image.open('gamemap.webp').convert('RGB'); a=np.asarray(im).astype(float).mean(2)
d=gaussian_filter(a,6)-gaussian_filter(a,.5)
# template: mean of clean sprigs, map px centres
S=[(1433,945),(785,1420-14),(1230,955-22),(1335,1172-8),(885,1650)]
def patch(x,y,arr=d): return arr[int(y/4)-4:int(y/4)+5,int(x/4)-5:int(x/4)+6]
def ncc(t):
    from scipy.signal import correlate
    t=t-t.mean(); o=np.ones_like(t); n=t.size
    c=correlate(d,t,'same'); m=correlate(d,o,'same')/n; v=correlate(d*d,o,'same')/n-m*m
    return c/(np.sqrt((t*t).sum())*np.sqrt(np.maximum(v,.3)*n))
t0=np.zeros((9,11))
# drawn sprig: middle diamond, two slanting side leaves
for r,row in enumerate(["...........","..#.....#..",".##.....##.",".#...#...#.","#...###...#","....###....",".....#.....",".....#.....","..........."]):
    for c,ch in enumerate(row): t0[r,c]=ch=='#'
n=ncc(t0)
for it in range(3):
    pk=(n==maximum_filter(n,(7,7)))&(n>.45)
    ys,xs=np.nonzero(pk); o=np.argsort(-n[ys,xs])[:30]
    t=np.mean([d[ys[i]-4:ys[i]+5,xs[i]-5:xs[i]+6] for i in o if 5<xs[i]<500 and 5<ys[i]<500],0); n=ncc(t)
pk=(n==maximum_filter(n,(5,5)))&(n>.55); ys,xs=np.nonzero(pk)
P=[(int(x*4+2),int(y*4+2),float(n[y,x])) for x,y in zip(xs,ys) if 145<x<390 and 145<y<420]
json.dump(P,open('scratch/sprigs.json','w')); print(len(P))
g=im.resize((2048,2048)); D=ImageDraw.Draw(g)
for x,y,s in P: D.ellipse([x-5,y-5,x+5,y+5],outline=(255,0,0) if s>.65 else (0,0,255),width=2)
g.crop((560,560,1580,1700)).save('views/sprigs.png')
