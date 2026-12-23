import sys; sys.path.insert(0,'scratch')
from contour import rings
for r in rings(-0.6,(380,130,1665,1350),open_=5,tol=3,minA=20000,invert=True): print('lakeN',len(r),r)
