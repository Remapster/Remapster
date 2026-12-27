exec(open('scratch/try.py').read().split("a0,h0=run([])")[0])
from concurrent.futures import ThreadPoolExecutor
import threading,os
def run(ops,k):
    t=json.loads(json.dumps(base));t['trims'][0]['ops']+=ops;p=os.getcwd()+f'/scratch/t_{k}.json';json.dump(t,open(p,'w'))
    o=subprocess.run(['./mg','extract','cover','55/2','--trim-file',p,'--no-history'],capture_output=True,text=True,stdin=subprocess.DEVNULL);os.remove(p)
    a,v,h=map(float,re.search(r'caves \| ([\d.]+) \| [\d.]+ \| ([\d.]+) \| ([\d.]+)',o.stdout).groups());return a,a*h
a0,h0=run([],'b')
def cost(b,k):
    a,h=run([{"op":"notfloor","box":[round(x,2) for x in b[:4]],"h":[round(x,2) for x in b[4:]],"why":"t"}],k)
    return h0-h,(a0-a)-(h0-h)
def fit(k):
    b=list(B[k]);g,l=cost(b,k);s=g-1.5*l
    for step in (.3,.12):
        imp=True
        while imp:
            imp=False
            for i in range(6):
                if i==4: continue
                size=b[i%2+2]-b[i%2] if i<4 else b[5]-b[4]
                c=list(b);c[i]+=(1 if i<2 else -1)*size*step
                g2,l2=cost(c,k)
                if g2-1.5*l2>s+.05: b,g,l,s,imp=c,g2,l2,g2-1.5*l2,True
    return k,[round(x,2) for x in b],round(g,1),round(l,1)
with ThreadPoolExecutor(6) as ex:
    for r in ex.map(fit,['p60','p104','p29','p10','p11','p25','p140','p42']): print(r,flush=True)
