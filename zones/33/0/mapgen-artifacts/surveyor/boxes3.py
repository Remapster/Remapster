# boxes that lie on solid land (no visible low floor in them) and cover the buried water sheet
import numpy as np, json, heapq
from PIL import Image, ImageDraw
R=4; N=512*R
red=np.load('scratch/red.npy')
low=Image.new('1',(N,N)); d=ImageDraw.Draw(low)
for f in json.load(open('walkable.geojson'))['features']:
    p=f['properties']
    if p['h'][0]>1.4: continue
    g=f['geometry']; polys=[g['coordinates']] if g['type']=='Polygon' else g['coordinates']
    for po in polys:
        t=Image.new('1',(N,N)); e=ImageDraw.Draw(t)
        e.polygon([(x*R-.5,y*R-.5) for x,y in po[0]],fill=1)
        for h in po[1:]: e.polygon([(x*R-.5,y*R-.5) for x,y in h],fill=0)
        low.paste(1,(0,0),t)
low=np.array(low)
print('low floor',low.sum()[path],'red',red.sum()[path],'red outside low',(red&~low).sum()[path])
bad=low&~red
m=~bad; 
yy,xx=np.nonzero(red); y0,y1,x0,x1=yy.min(),yy.max()+1,xx.min(),xx.max()+1
m=m[y0:y1,x0:x1]; r=red[y0:y1,x0:x1].copy()
S=1; h2,w2=m.shape[0]//S*S,m.shape[1]//S*S
M=m[:h2,:w2].reshape(h2//S,S,w2//S,S).all((1,3)); W=r[:h2,:w2].reshape(h2//S,S,w2//S,S).sum((1,3)).astype(np.int64)
rects=set(); H=[0]*M.shape[1]
for y in range(M.shape[0]):
    row=M[y]; H=[H[i]+1 if row[i] else 0 for i in range(len(H))]
    st=[]
    for x in range(len(H)+1):
        h=H[x] if x<len(H) else 0; s=x
        while st and st[-1][1]>h:
            s,hh=st.pop()
            if y+1==M.shape[0] or not M[y+1,s:x].all():
                if hh*(x-s)>=16: rects.add((s,y-hh+1,x,y+1))
        if h and (not st or st[-1][1]<h): st.append((s,h))
rects=np.array(list(rects)); print('maximal rects',len(rects))
tot=W.sum(); out=[]; got=0
while len(out)<1000:
    I=np.zeros((M.shape[0]+1,M.shape[1]+1),np.int64); I[1:,1:]=W.cumsum(0).cumsum(1)
    a,b,c,e=rects.T
    g=I[e,c]-I[b,c]-I[e,a]+I[b,a]; k=g.argmax()
    if g[k]<4: break
    a,b,c,e=rects[k]; Q=np.nonzero(W[b:e,a:c]); 
    A,B,C,E=a+Q[1].min(),b+Q[0].min(),a+Q[1].max()+1,b+Q[0].max()+1   # shrink to what it covers
    W[b:e,a:c]=0; got+=g[k]
    out.append([float((A*S+x0)/R),float((B*S+y0)/R),float((C*S+x0)/R),float((E*S+y0)/R),float(g[k][path])])
    if len(out)%100==0: print(len(out),got/R/R,'left',(tot-got)[path])
json.dump(out,open('scratch/boxes3.json','w'))
