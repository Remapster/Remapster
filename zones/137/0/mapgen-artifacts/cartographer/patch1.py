p='scratch/widen.py';s=open(p).read()
def r(a,b):
    global s
    assert a in s,a
    s=s.replace(a,b)
r("""    cl=substring(cl,a,cl.length-6)
    w=unary_union([g,cl.buffer(6.3)])""","""    tb=tube(cl,n)
    w=unary_union([g,tb])""")
r("old={n:P(","""def tube(cl,n):
    L=cl.length; o=[]; T=16
    for k in range(int(L)+1):
        e=min(k if n not in(52,61) else 99, L-k)
        o.append(cl.interpolate(k).buffer(min(6.3,1.5+4.8*e/T)))
    return unary_union([unary_union([o[i],o[i+1]]).convex_hull for i in range(len(o)-1)])
old={n:P(""")
r("w=w.buffer(-3).buffer(3)","w=w.buffer(-1.2).buffer(1.2)")
r("w=unary_union([w,cl.buffer(6.3)])","w=unary_union([w,tb])")
r("[new[n].buffer(.7) for n in new]","[new[n].buffer(.7) for n in new if n not in(50,51)]")
open(p,'w').write(s)
