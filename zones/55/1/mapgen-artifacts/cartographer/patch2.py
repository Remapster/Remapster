s=open('scratch/build.py').read()
a="for k,(l,r,a) in B.items(): floor(a,[P(l)+P(r)[::-1]],'rm-f-floor_built','floor-L1')\n"
assert a in s
s=s.replace(a,"")
m="# banks under the bridges"
b="def ext(l,d=3):\n    def e(p,q):\n        n=((p[0]-q[0])**2+(p[1]-q[1])**2)**.5\n        return (round(p[0]+(p[0]-q[0])/n*d),round(p[1]+(p[1]-q[1])/n*d))\n    return [e(l[0],l[1])]+l+[e(l[-1],l[-2])]\n"
s=s.replace(m,b+m,1)
h="floor('north-beach',[P(\"1049,640"
i=s.index(h)
s=s[:i]+"for k,(_,_,a) in B.items(): floor(a,[ext(P(BE[k][0]))+ext(P(BE[k][1]))[::-1]],'rm-f-floor_built','floor-L1')\n"+s[i:]
open('scratch/build.py','w').write(s)
