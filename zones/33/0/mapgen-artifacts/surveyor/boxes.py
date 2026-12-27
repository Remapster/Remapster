import numpy as np, json, glob, re
from PIL import Image
from scipy import ndimage as nd
R=4  # cells per map unit
red=np.zeros((512*R,512*R),bool); grn=red.copy()
for u in (100,180,260,340):
    for v in (100,180,260,340):
        im=np.array(Image.open(f'views/sea-cover-{u}-{v}-80.png').convert('RGB')).astype(int)
        # picture frame: 34 px margin each side
        s=(im.shape[1]-34-34)/80 if u else 0
        if u==100 and v==100: print(im.shape,s)
        for j in range(80*R):
            y=int(34+(j+.5)/R*s)
            x=(34+(np.arange(80*R)+.5)/R*s).astype(int)
            p=im[y,x]
            red[v*R+j,u*R:(u+80)*R]=(p[:,0]>190)&(p[:,1]<80)&(p[:,2]<80)
            grn[v*R+j,u*R:(u+80)*R]=(p[:,1]>170)&(p[:,0]<90)&(p[:,2]<110)
print('red m.u.2',red.sum()[path],'green',grn.sum()[path])
# labels printed over red
red=nd.binary_closing(red,iterations=4)&~grn
lab,n=nd.label(red); sz=np.bincount(lab.ravel()); 
for i in range(1,n+1):
    if sz[i]<8*R*R: red[lab==i]=False
# the causeway is a bridge, not a bank
red[int(359*R):int(380*R),int(252.5*R):int(259.5*R)]=False
red[int(412*R):int(424*R),int(253*R):int(259*R)]=False
np.save('scratch/red.npy',red)
left=red.copy(); out=[]
def best(m):
    H=np.zeros(m.shape[1],int); b=(0,)
    for y in range(m.shape[0]):
        H=np.where(m[y],H+1,0); st=[]
        if not H.any(): continue
        for x in range(m.shape[1]+1):
            h=H[x] if x<m.shape[1] else 0; s0=x
            while st and st[-1][1]>=h:
                s0,hh=st.pop()
                a=hh*(x-s0)
                if a>b[0]: b=(a,s0,y-hh+1,x,y+1)
            st.append((s0,h))
    return b
# largest rectangle, cells may be reused so boxes can overlap; gain counted on uncovered cells
tot=red.sum()
ys,xs=np.nonzero(red); 
while len(out)<400:
    # per component for speed
    L,k=nd.label(left)
    if not k: break
    cand=[]
    for i,sl in enumerate(nd.find_objects(L),1):
        b=best(L[sl]==i)
        if b[0]>=2.0*R*R: cand.append((b[0],b[1]+sl[1].start,b[2]+sl[0].start,b[3]+sl[1].start,b[4]+sl[0].start))
    if not cand: break
    for a,x0,y0,x1,y1 in cand:
        out.append((a/R/R,x0/R,y0/R,x1/R,y1/R)); left[y0:y1,x0:x1]=False
out.sort(reverse=True)
cum=np.cumsum([o[0] for o in out])
print('hidden',tot/R/R,'boxes',len(out)); 
for k in (20,50,80,100,150,200,300): 
    if k<=len(out): print(k,cum[k-1])
json.dump(out,open('scratch/boxes.json','w'))
