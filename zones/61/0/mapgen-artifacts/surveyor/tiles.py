import re,subprocess
t=subprocess.run(['./mg','extract','meshes','61/0','--name','^ri_tua'],capture_output=True,text=True).stdout
tiles=[]
for l in t.splitlines():
    m=re.match(r'(0:\d+) \| (\S+) \| \d+ \| \[(.*)\]',l)
    if m:
        b=[float(x) for x in m[3].split(',')]
        if b[0]<215 and not (205<b[0] and b[1]<215) or b[0]<205: tiles.append((m[1],m[2],b))
pts=[];own=[]
for i,n,b in tiles:
    for a in range(1,5):
        for c in range(1,5):
            pts+=['%.2f'%(b[0]+(b[2]-b[0])*a/5),'%.2f'%(b[1]+(b[3]-b[1])*c/5)];own.append(i)
r=subprocess.run(['./mg','extract','probe','61/0','--trim','island','--trim-file','scratch/base.json','--at']+pts,capture_output=True,text=True);print(r.returncode,r.stdout[-300:],r.stderr[-1500:])
s=open('scratch/probe.txt').read().split('\nprobe ')
print(len(s),len(own))
d={i:([],[],[]) for i,_,_ in tiles}
for i,x in zip(own,s):
    q=x.split('surfaces over the point')[-1]
    hs=[(float(m[1]),m[2]) for m in re.finditer(r'^\s+(-?[\d.]+) \| (0:\d+)',q,re.M)]
    mine=[h for h,k in hs if k==i]
    if len(mine)>=2 and max(mine)-min(mine)>5:
        d[i][0].append(min(mine)); d[i][1].append(max(mine)); 
    d[i][2].extend(k for h,k in hs if mine and h>max(mine))
for i,n,b in tiles:
    f,c,o=d[i]
    if f: print(i,n,b,'floor %.1f..%.1f ceil %.1f..%.1f'%(min(f),max(f),min(c),max(c)),len(f),sorted(set(o)))
    else: print(i,n,b,'none')
