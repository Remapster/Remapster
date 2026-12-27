import re,subprocess,sys
from collections import deque
P={'west 242,248':(239.5,245.5,245,250.5,'x'),'north 232,243':(229.5,240,235,246.5,'y'),'n 248,227':(245.5,224,251,230,'y'),'s 243,264':(239.5,261.5,246,266.5,'x'),'mid 247.5,242.5':(245.5,239.5,250.5,245,'y'),'east 287,248':(284,245.5,290,250.5,'x')}
S=.5
for n,(x0,y0,x1,y1,ax) in P.items():
    W=int((x1-x0)/S)+1;H=int((y1-y0)/S)+1
    a=[]
    for j in range(H):
        for i in range(W): a+=[str(x0+i*S),str(y0+j*S)]
    subprocess.run(['./mg','extract','probe','143/1','--trim','mine','--r','0.26','--at',*a],capture_output=True,text=True)
    t=open('scratch/probe.txt').read()
    c={}
    for b in t.split('probe 143/1')[1:]:
        m=re.search(r'at \(([\d.]+), ([\d.]+)\)',b)
        hs=[float(v) for v in re.findall(r'^\s+main \| \d+ \| (-?[\d.]+) \|',b,re.M)]
        c[(round((float(m[1])-x0)/S),round((float(m[2])-y0)/S))]=sorted(set(hs))
    seen=set(); q=deque()
    for (i,j),hs in c.items():
        if (i if ax=='x' else j)==0:
            for h in hs:
                if h<1.5: q.append((i,j,h)); seen.add((i,j,h))
    while q:
        i,j,h=q.popleft()
        for di,dj in((1,0),(-1,0),(0,1),(0,-1)):
            for g in c.get((i+di,j+dj),[]):
                if g-h<=1.0 and g<2 and (i+di,j+dj,g) not in seen: seen.add((i+di,j+dj,g)); q.append((i+di,j+dj,g))
    end=(W if ax=='x' else H)-1
    print(n,'reaches far side under 2 yalm:',any((s[0] if ax=='x' else s[1])==end for s in seen))
    r={}
    for i,j,h in seen: r[i,j]=min(h,r.get((i,j),9))
    for j in range(H): print(''.join('%3s'%(round(r[i,j]*10) if (i,j) in r else ('^' if c.get((i,j)) else '.')) for i in range(W)))
