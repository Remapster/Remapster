import sys;sys.path.insert(0,'scratch')
from pic import pic,H
import re
pic((936,1084,1004,1132),16,'scratch/q0.png')
pic((1024,1060,1100,1140),14,'scratch/q1.png')
def grid(x0,y0,x1,y1,s=2):
    print('     '+' '.join('%5d'%x for x in range(x0,x1,s)))
    for y in range(y0,y1,s):print(y,' '.join('%5.1f'%H[y,x] for x in range(x0,x1,s)))
grid(1100,888,1140,922)
grid(848,1190,872,1230)
grid(1012,1016,1068,1064)
