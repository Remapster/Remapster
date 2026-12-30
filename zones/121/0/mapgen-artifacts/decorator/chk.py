import sys;sys.path.insert(0,'scratch')
from geo import *
def hid(t):
    c=tree(*t).buffer(2.5).buffer(-1.5)
    loc=box(*c.bounds).buffer(14); f=free.intersection(loc)
    n=lambda g:[p for p in getattr(g,'geoms',[g]) if p.area>12]
    # pieces of local floor cut apart by crown
    out=[]
    for p in n(f):
        q=n(p.difference(c))
        if len(q)>1: out.append([(round(z.representative_point().x),round(z.representative_point().y),round(z.area)) for z in q])
        if not q: out.append('all')
    return round(c.intersection(free).area),out
if __name__=='__main__':
    for k,t in trees.items(): print(k,t,[round(v) for v in tree(*t).bounds],*hid(t),'trunks:',[a for a,b in trunks.items() if b.intersects(tree(*t).buffer(1))])
