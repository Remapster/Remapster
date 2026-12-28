import numpy as np
H=np.load('scratch/H.npy')
def show(x0,y0,x1,y1,s=4):
  for y in range(y0,y1,s): print(y,' '.join('%5.1f'%H[int(y*2+1),int(x*2+1)] if H[int(y*2+1),int(x*2+1)]>-90 else '   . ' for x in range(x0,x1,s)))
show(1716,1420,1884,1550,6)
show(1740,1304,1816,1344,3)
