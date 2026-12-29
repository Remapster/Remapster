import re
d=open('drawing.svg').read()
P={i:re.findall(r'(\d+),(\d+)',re.search(rf'id="wall-{i}"[^>]* d="([^"]+)"',d)[1]) for i in range(1,9)}
j=lambda p:'M'+' L'.join(','.join(q) for q in p)+' Z'
w=[]
for a,b in((1,5),(2,6),(3,7)):
    A,B=P[a],P[b]
    if B[0]==A[0] and B[-1]==A[-1]: B=B[::-1]
    assert A[-1]==B[0] and B[-1]==A[0],(a,b)
    w.append(j(A+B[1:-1]))
w.append(j(P[8])+' '+j(P[4]))
W=''.join(f'<path id="water-channel-{i}" data-layer="water" class="rm-f-water" fill-rule="evenodd" d="{s}"/>\n' for i,s in enumerate(w,1))
R={'northwest':((768,716,8,39),(768,773,8,39)),'north':((984,756,39,8),(1041,756,39,8)),'west':((640,1100,8,39),(640,1157,8,39))}
G=''.join(f'<rect id="gate-{n}-{k}" data-layer="landmarks" class="rm-f-paper rm-s-building" x="{x}" y="{y}" width="{a}" height="{b}"/>\n' for n,v in R.items() for k,(x,y,a,b) in enumerate(v,1))
s=open('decor.svg').read()
s=re.sub(r'<(path|rect) id="(water-channel|gate)-[^>]*/>\n','',s)
s=s.replace('data-name="Channel">\n','data-name="Channel">\n'+W).replace('data-name="Gates">\n','data-name="Gates">\n'+G)
open('out/decor.svg','w').write(s)
