import sys;sys.path.insert(0,'.')
import numpy as np, scipy.ndimage as nd
import measure as m
def show(b,xs,ys):
    f,k,o=m.heights('islands',*b)
    print('     ',*['%5d'%x for x in xs])
    for y in ys: print(y,*['%5.1f'%f[int((y-o[1])*k),int((x-o[0])*k)] for x in xs])
show((1085,1085,1155,1155),range(1092,1150,4),range(1094,1150,4))
show((1470,865,1545,990),range(1476,1536,4),range(872,986,5))
show((930,1115,965,1160),range(934,962,3),range(1118,1156,3))
show((1345,1225,1380,1270),range(1350,1376,2),range(1230,1266,3))
