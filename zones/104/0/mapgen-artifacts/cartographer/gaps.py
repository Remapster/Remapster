import numpy as np
z=np.load('scratch/b.npz');f=z['f'];s=4;X0,Y0=640,580
def H(x,y): return f[int(round((y-Y0)*s)),int(round((x-X0)*s))]
def prof(n,a,b):
    # crossing the middle of the gap a-b, at right angles
    a=np.array(a,float);b=np.array(b,float);m=(a+b)/2;d=(b-a)/np.hypot(*(b-a));p=np.array([-d[1],d[0]])
    best=None
    for t in np.arange(-3,3.1,.5):
        v=[H(*(m+d*t+p*u)) for u in np.arange(-8,8.1,.5)]
        st=max(abs(v[i+1]-v[i]) for i in range(len(v)-1))
        if best is None or st<best[0]: best=(st,t,v)
    print(n,'gap',round(float(np.hypot(*(b-a))),1),'max step per .5px(0.6yalm)',round(float(best[0]),2),'at',best[1],[round(float(x),1) for x in best[2]][::2])
import json
B=json.load(open('scratch/banks.json'))
e={'4':0}
for i,j in [(5,6),(7,8),(12,13),(14,15),(21,22),(23,24),(27,28),(29,30),(32,33),(34,35),(36,37)]:
    c=min(((p,q) for p in (B[i][0],B[i][-1]) for q in (B[j][0],B[j][-1])),key=lambda t:np.hypot(t[0][0]-t[1][0],t[0][1]-t[1][1]))
    prof((i,j),*c)
prof('ramp784',(784,1168),(783,1176))
print('F7 rim')
for x in range(756,832,4): 
    v=[(y,H(x,y)) for y in np.arange(868,896,.5)]
    k=max(range(2,len(v)),key=lambda i:abs(v[i][1]-v[i-1][1])); print(x,v[k][0],round(float(v[k-1][1]),1),round(float(v[k][1]),1))
print('H12')
