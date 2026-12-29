exec(open('scratch/rocks.py').read())
for a,q in sorted(R2,key=lambda t:-t[0]): print(round(a,1),[round(v) for v in q.centroid.coords[0]],[round(v,1) for v in q.bounds])
