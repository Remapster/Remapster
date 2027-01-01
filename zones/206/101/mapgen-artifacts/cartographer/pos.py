import math
for k in range(6):
  for s in(-1,1):
    a=math.radians(60*k);dx,r=s*48,364
    print(round(1088+r*math.sin(a)+dx*math.cos(a)),round(1004-r*math.cos(a)+dx*math.sin(a)),(60*k-s*5)%360,k,s)
