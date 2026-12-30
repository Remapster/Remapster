# floor heights of every storey at points, from mg view's own list
import subprocess,re,json,os,sys
from concurrent.futures import ThreadPoolExecutor
P='scratch/probes.json';C=json.load(open(P)) if os.path.exists(P) else {}
def one(q):
    r=subprocess.run(['./mg','view','7/0','--at',q,'--yaw','0','--height','40','--size','64x48','--out',f'views/p_{q.replace(",","_")}.png'],capture_output=True,text=True)
    m=re.search(r'floors here[^:]*: (.*)',r.stdout);return q,(m[1] if m else (r.stderr[-80:] or 'none'))
def probe(L):
    t=[q for q in L if q not in C]
    with ThreadPoolExecutor(6) as e:
        for q,v in e.map(one,t):C[q]=v
    json.dump(C,open(P,'w'));return {q:C[q] for q in L}
def main(q):return sorted({float(a) for a in re.findall(r'(-?[\d.]+) main',C[q])})
if __name__=='__main__':
    x0,x1,dx,y0,y1,dy=map(float,sys.argv[1:7]);X=[];x=x0
    while x<=x1+1e-6:X.append(round(x,2));x+=dx
    y=y0
    while y<=y1+1e-6:
        L=[f'{a:g},{round(y,2):g}' for a in X];probe(L);print(f'{y:7.2f}',' | '.join(f'{a:g}:'+','.join(f'{v:.0f}' for v in main(q)) for a,q in zip(X,L)),flush=True);y+=dy
