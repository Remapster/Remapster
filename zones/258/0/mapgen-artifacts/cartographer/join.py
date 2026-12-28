import re
P='out/drawing.svg'; s=open(P).read()
def grp(m):
    ls=m[2].split('\n'); L=[];
    rows=[]
    for l in ls:
        q=re.match(r'<path id="([^"]+)" class="rm-s-wall_built" data-layer="walls" d="([^"]+)"/>$',l)
        if q and 'Z' not in q[2]:
            rows.append([q[1],[tuple(map(int,t.split(','))) for t in re.findall(r'-?\d+,-?\d+',q[2])]])
        else: L.append(l)
    from collections import Counter
    ch=True
    while ch:
        ch=False; n=Counter(e for _,c in rows for e in(c[0],c[-1]))
        for a in range(len(rows)):
            for b in range(a+1,len(rows)):
                A,B=rows[a][1],rows[b][1]
                for e in (A[0],A[-1]):
                    if n[e]==2 and e in (B[0],B[-1]) and A[0]!=A[-1] and rows[a][0].split('-')[0]==rows[b][0].split('-')[0]:
                        x=A if A[-1]==e else A[::-1]; y=B if B[0]==e else B[::-1]
                        c=x+y[1:]; i=1
                        while i<len(c)-1:
                            p,q,r=c[i-1:i+2]
                            if (q[0]-p[0])*(r[1]-q[1])==(q[1]-p[1])*(r[0]-q[0]): c.pop(i)
                            else: i+=1
                        pid=max((rows[a],rows[b]),key=lambda r:('-t' in r[0],len(r[1])))[0]
                        rows[a]=[pid,c]; rows.pop(b); ch=True; break
                if ch:break
            if ch:break
    out=[]
    for i,c in rows:
        z=c[0]==c[-1]; c=c[:-1] if z else c
        out.append(f'<path id="{i}" class="rm-s-wall_built" data-layer="walls" d="M'+' L'.join(f'{x},{y}' for x,y in c)+(' Z' if z else '')+'"/>')
    print(m[1][:30],len(ls),len(L)+len(out))
    return m[1]+'\n'.join([l for l in L if l]+out)+'\n</g>'
s=re.sub(r'(<g id="[^>]*>\n)(.*?)</g>',grp,s,flags=re.S); open(P,'w').write(s)
