import sys; sys.path.insert(0,'.')
import measure, numpy as np
F,k,o=measure.heights('ground',700,770,1200,1345)
print('      '+' '.join(f'{x:4d}' for x in range(842,866)))
for y in range(1126,1148): print(y,' '.join(f'{F[int((y-770)*k),int((x-700)*k)]:4.0f}' for x in range(842,866)))
