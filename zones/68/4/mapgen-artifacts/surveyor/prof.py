import subprocess,re
W=[(253.3,269),(260,267),(265,257.5),(270,260.5),(254.3,258),(258.3,259.5),(261,262),(258.5,263),(231,262.5),(236,264.5),(229,264),(232,265.5)]
a=[str(c) for p in W for c in p]
subprocess.run(['./mg','extract','probe','68/4','--trim','cave',"--r","0.6",'--at',*a],stdout=subprocess.DEVNULL)
for b in open('scratch/probe.txt').read().split('probe 68/4 ')[1:]:
    p=re.search(r'at \((.*?)\)',b)[1]; h={}
    for m in re.finditer(r'main \| \d \| (\S+) \| [^|]+ \| (\d+)',b):
        h[float(m[1])]=h.get(float(m[1]),0)+int(m[2])
    # clusters split by gaps over 1 yalm
    ks=sorted(h);cl=[]
    for k in ks:
        if cl and k-cl[-1][1]<=.8: cl[-1][1]=k;cl[-1][2]+=h[k]
        else: cl.append([k,k,h[k]])
    print(p,' '.join(f'[{x[0]}..{x[1]}]x{x[2]}' for x in cl))
