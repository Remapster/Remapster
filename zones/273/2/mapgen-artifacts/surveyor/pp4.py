import subprocess,re,json,os,sys
P=os.getcwd()
def stat(f):
    pts=[(u/2,v/2) for u in range(500,520) for v in range(580,606)]
    a=[str(x) for p in pts for x in p]
    r=subprocess.run(['./mg','extract','probe','273/2','--trim','tunnels','--trim-file',P+'/scratch/'+f,'--r','0.2','--at']+a,capture_output=True,text=True)
    t=open('scratch/probe.txt').read(); d={}
    for blk in t.split('\nprobe '):
        m=re.search(r'at \(([\d.]+), ([\d.]+)\)',blk)
        if m: d[m[1],m[2]]=[(L,float(h),s) for L,h,s in re.findall(r'main \| +(-?\d+) \| (-?[\d.]+) \| ([^|]+?) \|',blk)]
    return d,r.stderr
a,e=stat('up1.json'); b,e2=stat('up1nf.json'); print(e[:200],e2[:200],len(a),len(b))
import collections
c=collections.Counter()
low=0;ex=[]
for k in a:
    for x in a[k]: c['before',x[2],x[0],'low' if x[1]<-46 else 'high']+=1
    for x in b[k]: c['after',x[2],x[0],'low' if x[1]<-46 else 'high']+=1
    if any(x[1]<-46 for x in a[k]) and any(x[1]>-46 for x in a[k]) and len(ex)<4: ex.append((k,a[k][:3],a[k][-2:],b[k][:3],b[k][-2:]))
for k,v in sorted(c.items()): print(k,v)
for x in ex: print(x)
