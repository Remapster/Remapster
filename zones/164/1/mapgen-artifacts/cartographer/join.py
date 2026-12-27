import re
p='out/drawing.svg'; s=open(p).read()
J=[(1000,858),(1080,922),(1020,986),(913,1166),(943,1166),(1041,1166),(1071,1166),(1166,977),(1166,1007)]
rx=re.compile(r'<path id="([^"]+)" class="rm-s-wall_built" data-layer="walls" d="([^"]+)"/>\n')
P={m[1]:[tuple(map(int,q.split(','))) for q in re.findall(r'-?\d+,-?\d+',m[2])] for m in rx.finditer(s) if 'Z' not in m[2]}
dead=set()
for j in J:
    a,b=[i for i in P if i not in dead and j in (P[i][0],P[i][-1])]
    if a.startswith('wall-t')<b.startswith('wall-t'): a,b=b,a
    A,B=P[a],P[b]
    if A[-1]!=j:A=A[::-1]
    if B[0]!=j:B=B[::-1]
    P[a]=A[:-1]+B[1:]; dead.add(b); print(b,'->',a)
def f(m):
    if m[1] in dead:return ''
    if m[1] not in P:return m[0]
    return m[0].replace(m[2],'M'+' L'.join('%d,%d'%q for q in P[m[1]]))
open(p,'w').write(rx.sub(f,s))
