import sys; sys.path.insert(0,'.')
import measure, numpy as np
F,k,o=measure.heights('ground',700,770,1200,1345)
def grid(x0,y0,x1,y1,s=3):
    print('      '+' '.join(f'{x:4d}' for x in range(x0,x1,s)))
    for y in range(y0,y1,s):
        print(y,' '.join('   .' if np.isnan(v) else f'{v:4.0f}' for v in (F[int((y-o[1])*k),int((x-o[0])*k)] for x in range(x0,x1,s))))
grid(900,775,960,835); print(); grid(774,1015,830,1080); print(); grid(840,1220,905,1275)
print();grid(866,872,922,924); print(); grid(912,1005,948,1050); print(); grid(1130,965,1162,1078)
print(); grid(840,900,860,970)
