p='out/drawing.svg'; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
r("L1165,1463 L1171,1471","L1163,1461 L1168,1471",2)
r('d="M1171,1471 L1200,1471 L1200,1494 L1175,1494 Z"','data-covered="no" d="M1168,1471 L1200,1471 L1201,1488 L1200,1507 L1167,1507 L1168,1488 Z"')
r('data-layer="context" d="M470,493','data-layer="context" data-covered="no" d="M470,493')
open(p,'w').write(s)
