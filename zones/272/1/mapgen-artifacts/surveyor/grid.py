import subprocess,re,sys
def grid(u0,u1,v0,v1,s):
    pts=[(u,v) for v in range(v0,v1+1,s) for u in range(u0,u1+1,s)]
    subprocess.run(['./mg','extract','probe','272/1','--trim','caves','--at']+[str(c) for p in pts for c in p],capture_output=True)
    d={}
    for b in open('scratch/probe.txt').read().split('\nprobe ')[0:]:
        m=re.search(r'at \((\d+), (\d+)\)',b)
        hs=sorted({round(float(x)) for x in re.findall(r'^\s+(-?[\d.]+) \| 0:\d+ (?!_)',b.split('surfaces over')[-1],re.M)})
        d[int(m[1]),int(m[2])]=(f'{hs[0]}/{hs[-1]}' if len(hs)>1 else str(hs[0]) if hs else '.')
    print('v\\u',*[f'{u:>6}' for u in range(u0,u1+1,s)])
    for v in range(v0,v1+1,s): print(v,*[f'{d.get((u,v),"?"):>6}' for u in range(u0,u1+1,s)])
grid(*map(int,sys.argv[1:]))
