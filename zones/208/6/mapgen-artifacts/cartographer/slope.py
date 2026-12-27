# mean slope over 1.25 yalm, from measure.py grid: degrees, for a box
import json,sys,subprocess,math
u0,v0,u1,v1,s=map(int,sys.argv[1:6])
t=subprocess.run(['./mgpy','measure.py','grid',*map(str,(u0,v0,u1,v1)),'--step',str(s),'--trim','caves'],capture_output=True,text=True).stdout.splitlines()
hdr=t[1].split()[3:];rows=[]
for l in t[2:]:
    p=l.split()
    rows.append((p[0],[None if x=='-' else float(x) for x in p[1:]]))
print('     '+' '.join(f'{h:>4}' for h in hdr))
for i,(v,r) in enumerate(rows):
    o=[]
    for j in range(len(r)):
        def g(a,b): return rows[a][1][b] if 0<=a<len(rows) and 0<=b<len(r) else None
        c=[g(i,j-1),g(i,j+1),g(i-1,j),g(i+1,j)]
        if None in c or r[j] is None:o.append('   .');continue
        d=math.hypot(c[1]-c[0],c[3]-c[2])/(2*s/3.2)
        o.append(f'{math.degrees(math.atan(d)):4.0f}')
    print(f'{v:>5}'+' '.join(o))
