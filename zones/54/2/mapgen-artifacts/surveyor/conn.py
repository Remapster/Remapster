import subprocess,re,sys
def run(u0,v0,u1,v1,step=1):
    pts=[(u,v) for v in range(v0,v1+1,step) for u in range(u0,u1+1,step)]
    out=subprocess.run(['./mg','extract','probe','54/2','--trim','reef','--r','0.5','--at']+[str(x) for p in pts for x in p],capture_output=True,text=True).stdout
    d={}
    for l in out.splitlines():
        m=re.match(r'(\d+) (\d+) \| (.*?) \|',l)
        if m:
            hs=re.findall(r'(visible|hidden|empty|unreached|untargeted) (-?[\d.]+)',m[3])
            d[int(m[1]),int(m[2])]=min((float(h) for s,h in hs if s!='unreached'),default=None)
    print('     '+''.join(f'{u:4d}' for u in range(u0,u1+1,step)))
    for v in range(v0,v1+1,step):
        print(f'{v:4d} '+''.join('   .' if d.get((u,v)) is None else f'{d[u,v]:4.0f}' for u in range(u0,u1+1,step)))
run(186,296,212,320); run(224,150,246,170); run(286,192,306,214)
