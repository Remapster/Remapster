s=open('scratch/fit.py').read()
a=s.index("        best=min(")
b=s.index("        print(t,k")
s=s[:a]+"""        L=[p for p in pts if abs(p[0]-t[0])<50 and abs(p[1]-t[1])<100]
        cand=sorted((math.hypot(i,j),i,j) for i in range(-24,25) for j in range(-10,40))
        full,pts=pts,L
        best=next(((round(q,1),t[0]+i,t[1]+j) for q,i,j in cand if clear(t[0]+i,t[1]+j,k)[0]>=2.5),None)
        pts=full
"""+s[b:]
s=s.replace("(a[0]-b[0])*2","").replace("int(math.dist(a,b)*2)","int(math.dist(a,b))")
open('scratch/fit2.py','w').write(s)
