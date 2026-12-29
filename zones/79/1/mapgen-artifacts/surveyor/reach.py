import numpy as np, re, subprocess, sys
from PIL import Image
from scipy import ndimage as ni
im=np.asarray(Image.open('views/surface-depth-128-156-256.png').convert('RGB')).astype(float)[34:34+2048,34:34+2048]
lum=im.sum(2)
# calibrate with probe points
rng=np.random.default_rng(1); pts=[]
raw=open('scratch/cal.txt').read() if len(sys.argv)<2 else ''
rows=[]
for l in raw.splitlines():
    m=re.match(r'([\d.]+) ([\d.]+) \|.*\| h (-?[\d.]+), 0:\d+ goz_ji',l)
    if m: rows.append([float(x) for x in m.groups()])
rows=np.array(rows)
L=np.array([lum[int((v-156)*8),int((u-128)*8)] for u,v,_ in rows])
o=np.argsort(L); 
P=np.polyfit(L,rows[:,2],5); r=np.polyval(P,L)-rows[:,2]
good=abs(r)<2; P=np.polyfit(L[good],rows[good,2],5); r=np.polyval(P,L)-rows[:,2]
print('n',len(L),'median abs err',np.median(abs(r)))
sat=im.max(2)-im.min(2)
H=np.polyval(P,lum); H=ni.median_filter(H,5)
np.save('scratch/H.npy',H)
