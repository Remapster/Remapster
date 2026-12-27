# probe a grid of points in a box; list heights of valley-tile and cliff-tile tops
import subprocess,re,sys
def grid(b,step):
    a=[]
    v=b[1]+step/2
    while v<b[3]:
        u=b[0]+step/2
        while u<b[2]: a+= [str(round(u,1)),str(round(v,1))]; u+=step
        v+=step
    t=subprocess.run(['./mg','extract','probe','15/0','--trim','highlands','--at']+a,capture_output=True,text=True).stdout
    r=[]
    for l in t.splitlines():
        m=re.match(r'([\d.]+) ([\d.]+) \|.*\| h (-?[\d.]+), \S+ (\S+)',l)
        if m: r.append((float(m[1]),float(m[2]),float(m[3]),m[4]))
    return r
B={'W hill':[168,226,200,256],'mid hill':[216,200,248,226],'J hill':[298,142,328,192],'K hill':[344,166,362,194],'east':[260,130,400,254]}
for n,b in B.items():
    r=grid(b,3 if n!='east' else 5)
    va=sorted(x[2] for x in r if re.match(r'pl_(sla|roa|slab)_?',x[3]) and 'mob' not in x[3])
    mo=sorted(x[2] for x in r if 'mob' in x[3])
    print(n,len(r),'valley tiles',va[:1],va[-4:],'hill tiles',mo[:2],mo[-2:])
    print('  hill tiles hist',[(k,sum(1 for x in mo if k<=x<k+5)) for k in range(-45,60,5)])
