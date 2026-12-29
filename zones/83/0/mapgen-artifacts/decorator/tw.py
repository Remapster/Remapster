src=open('scratch/spots.py').read().split("gaps=")[0]
exec(src)
O=unary_union(W)
r=[]
for k in (1,.95,.9):
  b=None
  for x2 in range(1660,1700):
    for y2 in range(1210,1260):
      x,y=x2/2,y2/2
      s=unary_union([box(x-9.7*k,y-30.5*k,x+9.7*k,y-20*k),box(x-7*k,y-30*k,x+7*k,y),box(x-11.7*k,y-4*k,x+11.7*k,y+.8*k)])
      d=s.distance(O)
      if b is None or d>b[0]:b=(round(d,2),x,y)
  print(k,b)
