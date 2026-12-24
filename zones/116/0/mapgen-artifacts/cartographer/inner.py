import sys; sys.path.insert(0,'scratch')
from base import *
m=main.simplify(.5); inn=m.buffer(-4); prepare(inn)
for p,c,l in traced():
  if l.length>8 and l.intersection(inn).length>.6*l.length:
    print(p.get('id'),p.get('data-kind') or '-',round(l.length),p.get('data-h'),p.get('d') if l.length>30 and c[0]!=c[-1] else [round(x) for x in l.bounds])
