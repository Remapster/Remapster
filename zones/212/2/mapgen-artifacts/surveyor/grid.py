import subprocess,re
pts=[]
def g(u0,v0,u1,v1,s=2):
    v=v0
    while v<=v1:
        u=u0
        while u<=u1: pts.append((u,v)); u+=s
        v+=s
R={'SW ramp':(172,264,200,290),'N ramp':(232,214,248,250),'NE ramp':(266,216,298,250),'S':(236,300,258,328),'E':(286,252,330,278),'links':(206,266,216,284),'links2':(268,268,276,284)}
names=[]
for k,b in R.items():
    n=len(pts); g(*b); names+= [k]*(len(pts)-n)
subprocess.run(['./mg','extract','probe','212/2','--trim','tunnel','--at']+[str(x) for p in pts for x in p],stdout=subprocess.DEVNULL)
t=open('scratch/probe.txt').read()
rows={}
for blk in re.split(r'(?m)^(?=probe )',t):
    m=re.match(r'probe .*? at \(([\d.]+), ([\d.]+)\)',blk)
    if not m: continue
    s=[float(x) for x in re.findall(r'(?m)^\s+(-?[\d.]+) \| \d+:\d+',blk)]
    f=[float(x) for x in re.findall(r'main \| -?\d+ \| (-?[\d.]+)',blk)]
    rows[(float(m[1]),float(m[2]))]=(s,f)
for k,b in R.items():
    print('##',k,'  cells: floor/ceiling (lowest/highest surface)')
    us=range(b[0],b[2]+1,2); print('v\\u  '+''.join(f'{u:>9}' for u in us))
    for v in range(b[1],b[3]+1,2):
        print(f'{v:>4} '+''.join((lambda r: f"{min(r[0]):.0f}/{max(r[0]):.0f}".rjust(9) if r and r[0] and r[1] else ('(%.0f/%.0f)'%(min(r[0]),max(r[0]))).rjust(9) if r and r[0] else '.'.rjust(9))(rows.get((float(u),float(v)))) for u in us))
