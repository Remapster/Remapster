import subprocess,re,sys
# section W-E through an island: floor spans (r small) against drawn surfaces
def probe(pts):
    a=[str(x) for p in pts for x in p]
    subprocess.run(['./mg','extract','probe','29/2','--trim','islands','--r','0.15','--at']+a,capture_output=True,text=True)
    t=open('scratch/probe.txt').read(); out=[]
    for b in re.split(r'(?m)^probe ',t)[1:]:
        m=re.search(r'at \(([-\d.]+), ([-\d.]+)\)',b)
        fl=sorted({float(x) for x in re.findall(r'main \| -?\d+ \| (-?[\d.]+) \|',b)},reverse=True)
        su=[(float(h),n.strip()) for h,n in re.findall(r'(?m)^\s+(-?[\d.]+) \| (\S+ \S+) \| (?:TOP|shows)',b)]
        out.append((m.group(1),m.group(2),fl,su))
    return out
for name,v,u0,u1 in [('A',194,120,144),('B',212,203,238),('C',219,305,328),('D',212,264,288),('E',252,162,176),('F',330,102,118),('G',285,399,425)]:
    print('==',name,'v',v)
    n=26
    for u,vv,fl,su in probe([(round(u0+(u1-u0)*i/(n-1),1),v) for i in range(n)]):
        print(u,'floor',fl[:8],'| drawn',[(h,x) for h,x in su[:3]])
