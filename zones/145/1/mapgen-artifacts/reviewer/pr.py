import sys
sys.path.insert(0,'.')
import measure,numpy as np
def rows(us,vs,vert=False):
    for v in vs:
        f,k,(ou,ov)=measure.heights('ground',us[0],v,us[1],v+1)
        print(v,' '.join('%.1f'%x for x in f[0][::2]))
print('ledge-1, u 976..1004 step 1px'); rows((976,1004),range(1256,1318,3))
print('ledge-2, u 1244..1272'); rows((1244,1272),range(1386,1512,4))
