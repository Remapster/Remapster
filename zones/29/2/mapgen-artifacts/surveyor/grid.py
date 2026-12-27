import json,subprocess,re,collections
ops=[o for o in json.load(open('scratch/try-plates.json'))['trims'][0]['ops'] if o['op']=='notfloor']
tot=collections.Counter()
for o in ops:
    u0,v0,u1,v1=o['box']; H=(o['h'][0]+o['h'][1])/2; pts=[]
    s=4.1
    u=u0+1.3
    while u<u1:
        v=v0+1.1
        while v<v1: pts.append((round(u,1),round(v,1))); v+=s
        u+=s
    a=[str(x) for p in pts for x in p]
    subprocess.run(['./mg','extract','probe','29/2','--trim','islands','--r','0.13','--at']+a,capture_output=True)
    c=collections.Counter(); at=[]
    for b in re.split(r'(?m)^probe ',open('scratch/probe.txt').read())[1:]:
        m=re.search(r'at \(([-\d.]+), ([-\d.]+)\)',b).groups()
        fl=[float(x) for x in re.findall(r'main \| -?\d+ \| (-?[\d.]+) \|',b)]
        su=[float(x) for x in re.findall(r'(?m)^\s+(-?[\d.]+) \| \S+ \S+ \| (?:TOP|shows)',b)]
        if not any(abs(f-H)<.2 for f in fl): c['no sheet']+=1; continue
        near=[x for x in su if abs(x-H)<=.6]
        if near: c['DRAWN AT SHEET']+=1; at.append((m,near[0],max(fl)))
        elif su and max(su)>H: c['buried']+=1
        elif su: c['drawn only below']+=1
        else: c['nothing drawn']+=1
    tot+=c; print(H,o['box'],dict(c),at,flush=True)
print('ALL',dict(tot))
