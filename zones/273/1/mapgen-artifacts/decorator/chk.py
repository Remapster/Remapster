exec(open('scratch/fit.py').read().split('import sys')[0])
from shapely.affinity import scale
A={'1':scale(curve(635,926,9),-1,1,origin=(635,926)),'3':curve(559,993,-3),'4':curve(711,994,179),'5':curve(636,1056,185)}
for k,g in A.items(): print(k,round(g.distance(walls),1),[n for n,l in led.items() if l.intersects(g)])
