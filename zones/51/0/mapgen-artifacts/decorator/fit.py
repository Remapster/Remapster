import sys; sys.path.insert(0,'scratch')
from free import *
# exit type 2-line, 1-line; building/region sizes
for s in (42,34,32):
  for w,h in((199*s/42,89*s/42),(364*s/42,44*s/42)):
    r=[]
    for y in range(850,1500,3):
      for x in range(580,int(1140-w),4):
        b=box(x-4,y-4,x+w+4,y+h+4)
        if any(y<k<y+h for k in range(64,2000,128)) or cross(b): continue
        if all(abs(x-q[0])>24 or abs(y-q[1])>20 for q in r): r.append((x,y))
    print(s,int(w),int(h),r)
