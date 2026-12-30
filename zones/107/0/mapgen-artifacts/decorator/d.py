import sys; sys.path.insert(0,'.')
import svgq as Q, svgbanner as B, argparse
from shapely.geometry import box
B.Q=Q
sys.argv=['svgq','banner']
r=B.places
def places(n,blocked,g):
    for x in (1400,1408,1416):
        b=box(x,323,x+344,708);w=box(x,323,x+344,445)
        print(x,sorted((round(s.distance(b),1),round(s.distance(w),1),nm,t) for nm,s,t in blocked)[:4])
    print(list(B.heights(1))); return r(n,blocked,g)
B.places=places
Q.helper=(lambda o:lambda name,*a,**k:B if 'banner' in str(name) else o(name,*a,**k))(Q.helper)
Q.main()
