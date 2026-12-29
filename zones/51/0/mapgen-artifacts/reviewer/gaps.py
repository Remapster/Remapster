import re,math
p=[]
for l in open('scratch/finish.txt'):
    m=re.match(r'loose end: (\S+): a free end at (\d+),(\d+)',l)
    if m: p.append((m[1],int(m[2]),int(m[3])))
for i,a in enumerate(p):
    for b in p[i+1:]:
        d=math.dist(a[1:],b[1:])
        if d<=20: print(a,b,round(d,1))
