import re,io,contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(open('scratch/feet.py').read())
hill=sh['hill'][0]; f=.9
wl=next(l for i,l in W if i=='wall-taf9b7'); rock=Polygon(wl.coords)
A=scale(hill,f,f,origin=(0,0)); B=scale(A,-1,1,origin=(0,0))
def cands(q,xs):
    out=[]
    for x in xs:
        for y in range(1424,1448):
            p=translate(q,x/2,y/2)
            if rock.contains(p):
                c=wl.distance(p)-1.5
                if c>1.5: out.append((c,x/2,y/2,p))
    return out
a=cands(A,range(1508,1570)); b=cands(B,range(1580,1650))
best=max(((min(p[0],q[0],p[3].distance(q[3])),p,q) for p in a for q in b),key=lambda t:t[0])
m,p,q=best; print('northwest clearance',round(m,2),p[:3],q[:3])
s=open('out/decor.svg').read()
def st(i,**k):
    global s
    t=re.search(rf'<use id="{i}"[^>]*>',s)[0];n=t
    for a_,v in k.items(): n=re.sub(rf' {a_}="[^"]*"',f' {a_}="{v}"',n)
    s=s.replace(t,n)
w,h=36*f,34*f
st('rock-northwest-1',x=p[1],y=p[2],width=f'{w:.1f}',height=f'{h:.1f}')
X=round(q[1]-w/2)            # any mirror axis works: x' = 2X - x
st('rock-northwest-2',x=round(2*X-q[1],1),y=q[2],width=f'{w:.1f}',height=f'{h:.1f}',transform=f'translate({2*X} 0) scale(-1 1)')
st('pass-north-11',x='1013.4'); st('pass-west-4',x='870.0'); st('pass-north-9',x='952.0')
open('out/decor.svg','w').write(s)
