import numpy as np,sys
H=np.load('scratch/H.npy');S=3.125;O=34
def g(u0,v0,u1,v1,st=2):
  print('      '+''.join('%4d'%u for u in range(u0,u1,st)))
  for v in range(v0,v1,st): print('%4d  '%v+''.join('%4.0f'%H[int(O+v*S),int(O+u*S)] for u in range(u0,u1,st)))
  print()
g(388,286,416,310);g(290,268,332,326,2);g(134,300,158,340);g(324,338,366,402,2);g(360,346,412,406,3)
g(308,382,334,404);g(212,380,238,404);g(162,350,204,388)
