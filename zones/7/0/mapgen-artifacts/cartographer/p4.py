s=open('scratch/build.py').read()
a="    for l in lines(l):\n        if l.length>=(13"
assert a in s
s=s.replace(a,"    for l in map(unhook,lines(l)):\n        if l.length>=(13")
s=s.replace("ledges=[]\n","""ledges=[]
def unhook(l):
    c=list(l.coords)
    for _ in range(4):
        for side_ in(0,1):
            c=c[::-1]
            if len(c)>2:
                a,b,d=map(np.array,c[:3]);v,w=a-b,d-b
                if np.hypot(*v)<8 and v@w>-.35*np.hypot(*v)*np.hypot(*w): c=c[1:]
    return LineString(c)
""",1)
open('scratch/build.py','w').write(s)
