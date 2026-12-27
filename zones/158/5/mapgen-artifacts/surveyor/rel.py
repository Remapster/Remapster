import re,math
from collections import defaultdict
cur=None;S=defaultdict(list)
for l in open('scratch/grid.txt'):
    m=re.search(r'at \(([\d.]+), ([\d.]+)\)',l)
    if m: cur=(float(m[1]),float(m[2]))
    m=re.match(r'\s*main \| (\d+) \| ([-\d.]+) \| (\w+)',l)
    if m and cur: S[cur].append((float(m[2]),m[3]))
# height above local ramp for turn 6 (b=56)
R={}
for p,v in S.items():
    x,y=p; a=math.degrees(math.atan2(x-256,256-y))%360
    f=56+16*a/360
    R[p]=sorted((round(h-f,1),s) for h,s in v if -3<h-f<12)
xs=sorted({p[0] for p in S}); ys=sorted({p[1] for p in S})
print("max height over ramp (.=none, 0-9 yalm)")
for y in ys: print(f"{y:7.2f} "+"".join('.' if not R.get((x,y)) else (str(min(9,max(0,int(R[x,y][-1][0]+.5))))) for x in xs))
print("lowest"); 
for y in ys: print(f"{y:7.2f} "+"".join('.' if not R.get((x,y)) else (str(min(9,max(0,int(R[x,y][0][0]+.5))))) for x in xs))
from collections import Counter
c=Counter(round(h) for v in R.values() for h,s in v); print(sorted(c.items()))
