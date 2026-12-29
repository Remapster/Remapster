from lib import *
E=els()
for a in E:
    if a['data-layer'].startswith('floor') and 'east-plain' or 1:
        if a['id'].startswith('floor'):
            g=poly(a);print(a['id'],[round(v) for v in g.bounds],round(g.area),len(a['subs']),sum(len(p) for p,_ in a['subs']))
from collections import Counter
print(Counter((a['data-layer'],a['class']) for a in E))
