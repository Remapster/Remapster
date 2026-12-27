import re
from collections import Counter
p='out/drawing.svg'; s=open(p).read()
def sub(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
pat=re.compile(r'<path id="(wall-[^"]*)" class="rm-s-wall_built" data-layer="walls" d="M([\d, L]+)"( data-trace="tower")?/>\n')
def group(m):
    if 'id="round-hall"' in m[0]: return m[0]
    g=m[0]; L=[[a[1],a[2].split(' L'),a[3] or ''] for a in pat.finditer(g)]
    n0=len(L)
    while True:
        c=Counter(e for l in L for e in (l[1][0],l[1][-1]))
        pair=next(((i,j) for i in range(len(L)) for j in range(i+1,len(L))
          for e in {L[i][1][0],L[i][1][-1]}&{L[j][1][0],L[j][1][-1]} if c[e]==2),None)
        if not pair: break
        a,b=L[pair[0]],L.pop(pair[1])
        e=next(e for e in (a[1][0],a[1][-1]) if e in (b[1][0],b[1][-1]) and c[e]==2)
        A=a[1] if a[1][-1]==e else a[1][::-1]
        B=b[1] if b[1][0]==e else b[1][::-1]
        P=A+B[1:]
        if b[2] and not a[2]: a[0],a[2]=b[0],b[2]
        a[1]=P
    for l in L: # drop points on a straight run
        q=[tuple(map(int,x.split(','))) for x in l[1]]
        k=[q[0]]+[v for u,v,w in zip(q,q[1:],q[2:]) if (v[0]-u[0])*(w[1]-v[1])!=(v[1]-u[1])*(w[0]-v[0])]+[q[-1]]
        l[1]=[f'{x},{y}' for x,y in k]
    print(re.search('id="([^"]*)',g)[1],n0,'->',len(L))
    g=pat.sub('',g)
    new=''.join(f'<path id="{i}" class="rm-s-wall_built" data-layer="walls" d="M{" L".join(q)}"{t}/>\n' for i,q,t in L)
    return g.replace('</g>',new+'</g>')
s=re.sub(r'<g id=.*?</g>',group,s,flags=re.S)
w='class="rm-s-wall_built" data-layer="walls"'
sub('d="M954,980 L973,980 L982,984 A58,58 0 0,1 1043,969 L1043,954" data-trace="tower"/>',f'''d="M954,980 L973,980 L982,984" data-trace="tower"/>
<path id="wall-77" {w} d="M982,984 A58,58 0 0,1 1043,969"/>
<path id="wall-78" {w} d="M1043,969 L1043,954"/>''')
sub('d="M1069,954 L1069,972 L1064,982 A58,58 0 0,1 1079,1042 L1082,1043 L1094,1043"/>',f'''d="M1069,954 L1069,972 L1064,982"/>
<path id="wall-79" {w} d="M1064,982 A58,58 0 0,1 1079,1042"/>
<path id="wall-80" {w} d="M1079,1042 L1082,1043 L1094,1043"/>''')
sub('data-layer="context"','data-layer="context" data-covered="no"')
open(p,'w').write(s)
