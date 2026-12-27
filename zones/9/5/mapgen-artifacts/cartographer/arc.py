# circular arcs to cubic curves, so that they come out smooth
import re,math
p="out/drawing.svg";s=open(p).read()
def conv(d):
    t=re.findall(r'[A-Za-z]|-?[\d.]+',d);out=[];i=0;x=y=0;c=None
    while i<len(t):
        if t[i].isalpha(): c=t[i];i+=1
        if c in"Zz": out.append("Z");continue
        n={"M":2,"L":2,"H":1,"V":1,"Q":4,"C":6,"A":7}[c];v=list(map(float,t[i:i+n]));i+=n
        if c=="A":
            r,_,_,big,sw,X,Y=v;h=math.dist((x,y),(X,Y))/2;r=max(r,h)
            k=math.sqrt(max(r*r-h*h,0))/(2*h);sg=1 if (sw!=big) else -1
            cx=(x+X)/2-sg*k*(Y-y);cy=(y+Y)/2+sg*k*(X-x)
            a=math.atan2(y-cy,x-cx);b=math.atan2(Y-cy,X-cx);D=b-a
            if sw and D<0:D+=2*math.pi
            if not sw and D>0:D-=2*math.pi
            m=max(1,math.ceil(abs(D)/1.6));q=D/m;f=4/3*math.tan(q/4)
            for j in range(m):
                u=a+j*q;w=u+q;P=lambda A,g:(cx+r*(math.cos(A)-g*math.sin(A)),cy+r*(math.sin(A)+g*math.cos(A)))
                e=(X,Y) if j==m-1 else P(w,0)
                out.append("C"+" ".join("%d,%d"%(round(z[0]),round(z[1])) for z in(P(u,f),P(w,-f),e)))
            x,y=X,Y
        else:
            out.append(c+" ".join(("%g,%g"%(v[k],v[k+1]) for k in range(0,n,2))) if n>1 else c+"%g"%v[0])
            if c=="H":x=v[0]
            elif c=="V":y=v[0]
            else:x,y=v[-2:]
    return " ".join(out)
s=re.sub(r' d="([^"]*A[^"]*)"',lambda m:' d="'+conv(m[1])+'"',s)
for a,b in(("room-north-east","wall-t9f28b"),("room-east","wall-tdd8bf"),("room-south-east","wall-t1e925")):s=s.replace(f'id="{a}"',f'id="{b}"')
open(p,"w").write(s)
