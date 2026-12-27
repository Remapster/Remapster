import subprocess,re,collections,json
pts=[(x+.5,y+.5) for y in range(232,326,3) for x in range(216,400,3)]
a=[str(v) for p in pts for v in p]
subprocess.run(['./mg','extract','probe','29/1','--trim','islands','--at',*a],capture_output=True)
t=open('scratch/probe.txt').read()
out=[]
for s in re.split(r'(?=probe 29/1)',t):
    m=re.search(r'at \(([\d.]+), ([\d.]+)\)',s)
    if not m: continue
    fl=[float(x) for x in re.findall(r'main \| \S+ \| (-?[\d.]+) \|',s)]
    su=[(float(h),n) for h,n in re.findall(r'^\s+(-?[\d.]+) \| \S+ (\S+) \|',s.split('surfaces over')[-1],re.M)]
    out.append((float(m[1]),float(m[2]),fl,su))
json.dump(out,open('scratch/grid.json','w'))
print(len(out))
low=[o for o in out if any(-8.0<=f<=-7.85 for f in o[2])]
print('points with floor at -7.9:',len(low))
near=[o for o in low if any(abs(h+7.95)<1.0 for h,_ in o[3])]
print(' with a drawn surface within 1 yalm of it at the point:',len(near),[(o[0],o[1],[s for s in o[3] if abs(s[0]+7.95)<1]) for o in near][:15])
print(' nothing drawn above it:',sum(not any(h>-7 for h,_ in o[3]) for o in low))
c=collections.Counter(round(f) for o in out for f in set(o[2])); print(sorted(c.items()))
hi=collections.Counter(f for o in out for f in set(o[2]) if f<-3); print(sorted(hi.items())[:80])
