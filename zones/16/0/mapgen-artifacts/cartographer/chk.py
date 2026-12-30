import numpy as np
from PIL import Image
T=np.asarray(Image.open('scratch/texture.L0-640-950-1150-1410-x8.png').convert('L')).astype(float)
# strongest dark horizontal/vertical offset near every lattice line, wider search, over the yard's boxes
def scan(o,box,thr):
    x0,y0,x1,y1=box; A=T if o=='h' else T.T
    P=(y0,y1) if o=='h' else(x0,x1); S=(x0,x1) if o=='h' else(y0,y1); po=950 if o=='h' else 640; so=640 if o=='h' else 950
    for c in range(int((P[0]-po)*8),int((P[1]-po)*8)):
        l=A[c,int((S[0]-so)*8):int((S[1]-so)*8)]; n=np.minimum(A[c-6,int((S[0]-so)*8):int((S[1]-so)*8)],A[c+6,int((S[0]-so)*8):int((S[1]-so)*8)])
        d=(n-l)>12; f=np.convolve(d,np.ones(26)/26,'same')>.35
        i=np.nonzero(f)[0]
        if len(i)<50: continue
        for g in np.split(i,np.nonzero(np.diff(i)>26)[0]+1):
            if (g[-1]-g[0])/8>=9: print(o,round(c/8+po,2),round(g[0]/8+S[0],1),round(g[-1]/8+S[0],1),round(d[g[0]:g[-1]].mean(),2))
for b in [(815,1030,1000,1330)]:
    scan('h',b,0)
    scan('v',b,0)
