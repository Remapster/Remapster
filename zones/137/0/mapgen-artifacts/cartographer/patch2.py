p='scratch/widen.py';s=open(p).read()
a="    tb=tube(cl,n)\n"; assert a in s
s=s.replace(a,a+"    tb=tb.intersection(shapely.box(0,y0-(9 if n in(52,61) else 0),2000,y1))\n")
open(p,'w').write(s)
