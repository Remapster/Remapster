import re,numpy as np
from PIL import Image as I
rng={}
for l in open('scratch/t/log.txt'):
    m=re.match(r'(\d+) (\d+) .*height ([-\d.]+) \(dark\) to ([-\d.]+)',l)
    if m:rng[int(m[1]),int(m[2])]=(float(m[3]),float(m[4]))
im={k:np.array(I.open(f'views/surface-depth-{k[0]}-{k[1]}-64.png').convert('RGB')).astype(float) for k in rng}
print(im[96,192].shape)
T=[];C=[]
for l in open('scratch/cal.txt'):
    m=re.match(r'([\d.]+) ([\d.]+) \|.*\| h ([-\d.]+),',l)
    if not m:continue
    u,v,h=map(float,m.groups())
    k=(96+64*int((u-96)//64),128+64*int((v-128)//64))
    if k not in rng:continue
    a=im[k];lo,hi=rng[k];x=34+(u-k[0])*8;y=34+(v-k[1])*8
    T.append((h-lo)/(hi-lo));C.append(a[int(y),int(x)])
T=np.array(T);C=np.array(C);o=np.argsort(T)
for i in o[::max(1,len(o)//50)]:print(round(T[i],3),C[i])
