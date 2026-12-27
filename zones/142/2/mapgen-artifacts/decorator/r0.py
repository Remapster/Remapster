import re,json,math
p='out/decor.svg'; s=open(p).read()
tok=open('style/tokens.css').read().strip()
s=re.sub(r'(<style id="rm-tokens">\n).*?(\n</style>)',lambda m:m[1]+tok+m[2],s,flags=re.S)
dr=open('drawing.svg').read()
def inset(P,d):
    n=len(P); A=sum(P[i][0]*P[(i+1)%n][1]-P[(i+1)%n][0]*P[i][1] for i in range(n)); sg=1 if A>0 else -1
    out=[]
    for i in range(n):
        a,b,c=P[i-1],P[i],P[(i+1)%n]
        def nrm(u,v):
            dx,dy=v[0]-u[0],v[1]-u[1]; l=math.hypot(dx,dy); return(-dy/l*sg,dx/l*sg)
        n1,n2=nrm(a,b),nrm(b,c); k=d/(1+n1[0]*n2[0]+n1[1]*n2[1])
        out.append((round(2*(b[0]+k*(n1[0]+n2[0])))/2,round(2*(b[1]+k*(n1[1]+n2[1])))/2))
    return out
for rock,led in [('rock-north','ledge-t10658'),('rock-middle','ledge-t7fd9f'),('rock-south-west','ledge-1'),('rock-south-east','ledge-2')]:
    d=re.search(f'id="{led}"[^>]* d="([^"]+)"',dr)[1]
    P=[tuple(map(float,q.split(','))) for q in re.findall(r'[\d.]+,[\d.]+',d)]
    nd='M'+' L'.join('%g,%g'%q for q in inset(P,1.5))+' Z'
    s=re.sub(f'(id="{rock}"[^>]* d=")[^"]+',lambda m:m[1]+nd,s); print(rock,nd)
open(p,'w').write(s)
p='out/labels.json'; j=json.load(open(p))
for l in j['labels']:
    if l['id'].endswith('z3y8'):
        l['arrow']['gap']=62; l['label']['offset']=[162,0]
        l['note']='exits.json: the exit label compose generates (rid:z3y8>z3v1); the arrow starts where the drawn way ends, x 1344 (E-05)'
    elif l['id'].endswith('z3ya'):
        l['arrow']['gap']=8; l['label']['offset']=[0,120]
        l['note']='exits.json: the exit label compose generates (rid:z3ya>z3v3); at the end of the drawn way, which leaves southward (E-05)'
    else:
        l['anchor']['map']=[704,853]; l['arrow']['gap']=8; l['label']['offset']=[-108,5]
        l['note']='exits.json: the exit label compose generates (rid:z3y0>z3x3); the arrow starts in the middle of the end of the drawn way, x 704 (E-05); the text is 5 px lower to clear the grid line at y 832 (N-05)'
json.dump(j,open(p,'w'),indent=2,ensure_ascii=False)
