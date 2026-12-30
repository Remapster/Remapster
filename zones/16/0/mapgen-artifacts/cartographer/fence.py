import sys,re,glob,numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
import json
H=np.asarray(Image.open('heightmap.L0.webp').convert('RGBA')).astype(int)
def hgt(x0,y0,x1,y1):
    pass
def run(f):
    x0,y0,x1,y1=map(int,re.search(r'-(\d+)-(\d+)-(\d+)-(\d+)-x8',f).groups())
    T=np.asarray(Image.open(f).convert('L')).astype(float)
    return x0,y0,x1,y1,T
def dark(T,x0,y0,o,pos,a,b):
    # fraction of dark line px along lattice line pos, from a to b
    best=0
    for d in range(-3,4):
        c=int(round((pos-(x0 if o=='v' else y0))*8))+d
        s=(y0 if o=='v' else x0); i,j=int(round((a-s)*8)),int(round((b-s)*8))
        A=T if o=='h' else T.T
        if c-5<0 or c+5>=A.shape[0] or i<0 or j>A.shape[1]: return 0
        l=A[c,i:j]; n=np.minimum(A[c-4,i:j],A[c+4,i:j])
        best=max(best,((n-l)>12).mean())
    return best
out={}
for f in sys.argv[1:]:
    x0,y0,x1,y1,T=run(f)
    for o in 'hv':
        P=(y0,y1) if o=='h' else (x0,x1); S=(x0,x1) if o=='h' else (y0,y1)
        k=int(P[0]/3.2)+1
        while 3.2*k+1.6<P[1]-1:
            p=3.2*k+1.6; m=int(S[0]/3.2)+1; row=[]
            while 3.2*(m+1)+1.6<S[1]:
                a=3.2*m+1.6; row.append((a,dark(T,x0,y0,o,p,a,a+3.2))); m+=1
            i=0
            while i<len(row):
                if row[i][1]>=.35:
                    j=i
                    while j+1<len(row) and (row[j+1][1]>=.35 or (j+2<len(row) and row[j+1][1]>=.1 and row[j+2][1]>=.35)): j+=1
                    L=row[j][0]+3.2-row[i][0]
                    if L>=6.3: print(o,round(p,1),round(row[i][0],1),round(row[j][0]+3.2,1),round(L,1),round(float(np.mean([r[1] for r in row[i:j+1]])),2))
                    i=j
                i+=1
            k+=1
