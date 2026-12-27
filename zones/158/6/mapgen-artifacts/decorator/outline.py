# The tower's outer outline from the game map: symmetric, centred on 1024,1024, open where two corridors cross it.
C=1024
A=[(0,-533),(-92,-533),(-175,-498),(-238,-437)]
B=[(-244,-441),(-290,-446),(-312,-418),(-312,-380)]
D=[(-312,-380),(-324,-370),(-335,-354),(-338,-337)]
dg=lambda s:[(y,x) for x,y in reversed(s)]
L=lambda a,b:[a,b]
nw=[A,L(A[3],B[0]),B,D,dg(D),dg(B),L(dg(B)[3],dg(A)[0]),dg(A)]   # top to left
def rot(segs,sx,sy,rev):
    s=[[(sx*x,sy*y) for x,y in q] for q in segs]
    return [q[::-1] for q in s[::-1]] if rev else s
def split(q,t):
    a=[q];
    while len(a[-1])>1: a.append([((1-t)*p[0]+t*r[0],(1-t)*p[1]+t*r[1]) for p,r in zip(a[-1],a[-1][1:])])
    return [r[0] for r in a],[r[-1] for r in a[::-1]]
def cut(q,y):  # y grows downward along q
    lo,hi=0,1
    for _ in range(50):
        t=(lo+hi)/2
        if split(q,t)[0][-1][1]<y: lo=t
        else: hi=t
    return split(q,lo)
def d(segs):
    f=lambda p:"%d,%d"%(round(p[0]+C),round(p[1]+C))
    return "M"+f(segs[0][0])+"".join((" C" if len(s)==4 else " L")+" ".join(map(f,s[1:])) for s in segs)
ne=rot(nw,-1,1,False)        # top to right
se=rot(nw,-1,-1,True)        # right to bottom
sw=rot(nw,1,-1,False)        # bottom to left
nwr=rot(nw,1,1,True)         # left to top
up,rest=cut(ne[-1],882-C); _,mid=cut(rest,910-C); mid,_=cut(mid,1010-C)
_,low=cut(se[0],1038-C)
print(d([low]+se[1:]+sw+nwr+ne[:-1]+[up])); print(d([mid]))
