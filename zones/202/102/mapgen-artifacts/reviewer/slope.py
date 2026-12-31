import subprocess,re,sys,json,heapq,math
x0,y0,x1,y1=map(int,sys.argv[1:5])
import numpy as np
S=4
H={}
for x in range(x0,x1+1,S):
    n=(y1-y0)//S
    o=subprocess.run(['./mgpy','measure.py','profile',str(x),str(y0),str(x),str(y1),'--trim','arena','--n',str(n)],capture_output=True,text=True).stdout
    for l in o.splitlines():
        p=l.split()
        if len(p)==4:
            try:H[(int(float(p[0])),int(float(p[1])))]=float(p[3])
            except ValueError:pass
# fit plane in 5x5 window => slope
def sl(x,y):
    P=[(i*S/20,j*S/20,H[(x+i*S,y+j*S)]) for i in range(-1,2) for j in range(-1,2) if (x+i*S,y+j*S) in H]
    if len(P)<7:return None
    A=np.array([[a,b,1] for a,b,_ in P]);z=np.array([c for *_,c in P])
    a,b,_=np.linalg.lstsq(A,z,rcond=None)[0]
    return math.degrees(math.atan(math.hypot(a,b)))
print('slope deg; cols x',x0,'step',S)
for y in range(y0,y1+1,S):
    print(y,' '.join('%2s'%('--' if (v:=sl(x,y)) is None else int(v)) for x in range(x0,x1+1,S)))
