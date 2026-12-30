from h2 import *
L=unary_union([poly(C[f'cliff-{i}'][1]) for i in range(1,7)])
for n in ('floor-407','floor-456','floor-314'):
    f=F[n]; c=f.buffer(.2,join_style='mitre').buffer(-.2,join_style='mitre').difference(f)
    print(n,[([round(x,2) for x in p.bounds],round(p.area,3),'ink',round(p.intersection(L).area,3)) for p in getattr(c,'geoms',[c]) if p.area>.03])
