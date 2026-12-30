from geo import *
A=paths('scratch/r0.svg');B=paths('out/decor.svg')
for k in A:
    if A[k][1]!=B[k][1]:
        d=poly(A[k][1]).symmetric_difference(poly(B[k][1])).buffer(-.02); print(k,[([round(x,1) for x in p.bounds],round(p.area,2)) for p in getattr(d,'geoms',[d]) if p.area>.01])
