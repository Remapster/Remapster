s=open('scratch/build.py').read()
s=s.replace("U=cl(F.union(S).union(C).union(XX),2.5)","U=fill_small(cl(F.union(S).union(C).union(XX),2.5),36)")
s=s.replace("    final.append((s,q,l))","    if s=='BF': q=[(int(x),int(y)) for x,y in (fort if l.distance(fort)<5 else hut).exterior.coords]\n    final.append((s,q,l))")
open('scratch/build.py','w').write(s)
