import sys,os
sys.path.insert(0,os.getcwd());sys.path.insert(0,'scratch')
import numpy as np,measure,rot
h=measure.heights('street',0,0,2048,2048)[0];s=h.shape[0]/2048
def H(t,q):
    x,y=rot.P(t,q);return h[int(y*s),int(x*s)]
for t in list(range(-180,-20,10))+list(range(32,190,10)):
    qs=[q/2 for q in range(-240,40) if not np.isnan(H(t,q/2))]
    # contiguous block containing the stair near -25-ish drift
    runs=[];
    for q in qs:
        if runs and q-runs[-1][1]<=.5: runs[-1][1]=q
        else: runs.append([q,q])
    print(t,[(a,b,round(float(H(t,(a+b)/2)),1)) for a,b in runs if b-a>8])
