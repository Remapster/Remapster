import subprocess,re,sys,json
pts=[]
v=182
while v<332:
    u=188
    while u<322: pts+=[u,v]; u+=1
    v+=1
out={}
B=3000
for i in range(0,len(pts),B):
    r=subprocess.run(['./mg','extract','probe','273/2','--trim','none' if 0 else 'tunnels','--r','0.4','--at']+[str(x) for x in pts[i:i+B]],capture_output=True,text=True)
    if i==0: print(r.stdout[:300],r.stderr[:300])
    t=open('scratch/probe.txt').read()
    for blk in t.split('\nprobe ')[0:]:
        m=re.search(r'at \(([\d.]+), ([\d.]+)\)',blk)
        if not m: continue
        hs=[float(x) for x in re.findall(r'main \| -1 \| (-?[\d.]+)',blk)]
        s=[(float(a),b) for a,b in re.findall(r'^  (-?[\d.]+) \| 0:\d+ (\S+)',blk,re.M)]
        out[m[1]+','+m[2]]=[hs,s]
json.dump(out,open('scratch/grid.json','w'))
print(len(out))
