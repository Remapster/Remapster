from free import *
for nm,(X,Y) in {'fa':((740,1140),(620,1060)),'f4':((540,980),(1150,1500))}.items():
  for s in (42,36,34,32,26):
    for w,h in((199*s/42,89*s/42),(364*s/42,44*s/42)):
        r=[]
        for y in range(Y[0],int(Y[1]-h),3):
            for x in range(X[0],int(X[1]-w),4):
                b=box(x-3,y-3,x+w+3,y+h+3)
                if any(y<k<y+h for k in range(64,2000,128)) or cross(b): continue
                if all(abs(x-q[0])>30 or abs(y-q[1])>24 for q in r): r.append((x,y))
        print(nm,s,int(w),int(h),r)
