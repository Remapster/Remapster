import sys; sys.path.insert(0,'scratch')
from base import *
for b in [(1040,540,1085,600),(1105,745,1222,795),(1225,1062,1322,1085),(1130,1250,1360,1350),(935,705,975,765),(880,745,950,762)]:
  B=box(*b); print('##',b)
  for p,c,l in traced():
    if l.intersects(B): print(p.get('id'),p.get('data-kind'),p.get('data-h'),p.get('d'))
