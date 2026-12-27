import subprocess,re,sys
pts=[]
def grid(x0,y0,x1,y1,s=1):
    y=y0
    while y<=y1:
        x=x0
        while x<=x1: pts.append((x,y)); x+=s
        y+=s
name,x0,y0,x1,y1,s=sys.argv[1],*map(float,sys.argv[2:7])
grid(x0,y0,x1,y1,s)
subprocess.run(['./mg','extract','probe','272/2','--trim','cave','--at',*[str(v) for p in pts for v in p]],stdout=subprocess.DEVNULL)
t=open('scratch/probe.txt').read()
r=[]
for b in t.split('probe 272/2 layer')[1:]:
    q=b.split('to 3 under the top')[1]
    h=[float(a) for a in re.findall(r'\n\s+(-?\d+\.\d+) \|',q)]
    r.append((min(h),max(h)) if h else None)
xs=sorted({p[0] for p in pts}); 
print(name,'floor/ceiling; x:',xs)
n=len(xs)
for i in range(0,len(r),n):
    print('%6.1f '%pts[i][1],' '.join('%5.1f/%-4.1f'%v if v else '     .    ' for v in r[i:i+n]))
