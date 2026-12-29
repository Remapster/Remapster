s=open('scratch/build.py').read()
s=s.replace('data-layer="context" d=','data-layer="context" data-covered="yes" d=')
s=s.replace("n=0; out=[]; fn=0","""n=0; out=[]; fn=0
# whole wall lines, cut only at corners: each side goes to the area its middle lies in
def area_of(p,q):
    m=LineString([p,q]).centroid
    return min(A,key=lambda a:(box(*A[a][1]).distance(m),box(*A[a][1]).centroid.distance(m)))
per={a:[] for a in A}
for kind,w in walls:
    for l in lines(w):
        c=list(l.simplify(0).coords); segs=[(area_of(p,q),p,q) for p,q in zip(c,c[1:])]
        runs=[]
        for a,p,q in segs:
            if runs and runs[-1][0]==a: runs[-1][1].append(q)
            else: runs.append((a,[p,q]))
        if len(runs)>1 and c[0]==c[-1] and runs[0][0]==runs[-1][0]:
            runs[0]=(runs[0][0],runs[-1][1]+runs[0][1][1:]); runs.pop()
        for a,pts in runs: per[a].append(LineString(pts))
""")
s=s.replace("""    for kind,w in walls:
        for l in lines(w.intersection(c)):
            zone""","""    if 1:
        for l in per[a]:
            zone""")
s=s[:s.index("r=floor.difference(w")]
open('scratch/build.py','w').write(s)
