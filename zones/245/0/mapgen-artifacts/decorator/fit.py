import numpy as np
from PIL import Image
im=np.asarray(Image.open('views/texture.street-832-64-1856-832-x1-ruler.png').convert('RGB')).astype(int)[58:,38:]
dark=im.sum(2)<560
def m(x,y): return dark[y-64,x-832]
def fit(p):
    p=np.array(p,float);A=np.c_[2*p,np.ones(len(p))];b=(p**2).sum(1)
    s=np.linalg.lstsq(A,b,rcond=None)[0];r=(s[2]+s[0]**2+s[1]**2)**.5
    d=np.hypot(p[:,0]-s[0],p[:,1]-s[1])-r
    return s[:2].round(1),round(r,1),abs(d).max().round(1)
# upper tower west arc: outer(left) edges per row
L=[];R=[]
for y in range(240,540,10):
    xs=[x for x in range(900,1020) if m(x,y)]
    if xs: L.append((xs[0],y));R.append((xs[-1],y))
print('west arc',fit(L),fit(R),L[::5],R[::5])
P=[(1036,240),(1032,290),(1038,365),(1056,440),(1084,500),(1138,550),(1184,598),(1228,632),(1304,668),(1370,684),(1440,708),(1580,690),(1650,650),(1690,612)]
print('resid',fit(P))
cl=[(1046,610),(1046,640),(1060,700),(1095,755)]
o=[];i=[]
for y in range(600,760,8):
    xs=[x for x in range(1030,1150) if m(x,y)]
    o.append((xs[0],y))
for y in range(690,756,8):
    xs=[x for x in range(1030,1150) if m(x,y)]; i.append((next(x for x in range(xs[0],1160) if not m(x,y)),y))
for x in range(1232,1350,8):
    ys=[y for y in range(740,805) if m(x,y)]
    o.append((x,ys[-1])); 
    # inner
    k=ys[-1]
    while m(x,k):k-=1
    i.append((x,k))
print(o,i)
print('outer',fit(o),'inner',fit(i))
print('---')
o2=[p for p in o if not p[1]<616]; i2=i[:8]+i[9:]
fo=fit(o2);fi=fit(i2);print(fo,fi)
def cc(c1,r1,c2,r2):
    c1=np.array(c1,float);c2=np.array(c2,float);d=c2-c1;D=np.hypot(*d);a=(r1*r1-r2*r2+D*D)/2/D;h=max(r1*r1-a*a,0)**.5
    p=c1+a*d/D;n=np.array([-d[1],d[0]])/D
    return (p+h*n).round(1),(p-h*n).round(1)
RS=((1449,282),418);WA=((1362,312),432)
for n,f in(('o',fo),('i',fi)):
    print(n,'resid',cc(f[0],f[1],*RS),'west',cc(f[0],f[1],*WA))
def ly(c,r,p,q):
    p=np.array(p,float);q=np.array(q,float);d=q-p;c=np.array(c,float);f=p-c
    a=d@d;b=2*f@d;k=f@f-r*r;s=(b*b-4*a*k)**.5
    return [(p+t*d).round(1).tolist()+[round(t,2)] for t in((-b-s)/2/a,(-b+s)/2/a)]
print('resid x ramp walls',ly(*RS,(1217,654),(1243,608)),ly(*RS,(1238,666),(1264,620)))
for n,f in(('o',fo),('i',fi)):
    print(n,'square W',ly(f[0],f[1],(1113,781),(1133,747)),ly(f[0],f[1],(1133,747),(1157,760)),'neck',ly(f[0],f[1],(1157,760),(1167,742)),ly(f[0],f[1],(1176,771),(1186,753)),'E',ly(f[0],f[1],(1190,779),(1217,801)),'port',ly(f[0],f[1],(1304,735),(1350,748)),ly(f[0],f[1],(1307,715),(1357,730)),'upper',ly(f[0],f[1],(1121,602),(1090,570)))
