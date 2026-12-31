p='out/drawing.svg'; s=open(p).read()
R={'floor-1':[(960,768),(964,769),(966,773),(965,778),(961,780),(956,779),(954,775),(955,770)],
'floor-34':[(896,1024),(900,1025),(902,1029),(901,1034),(897,1036),(892,1035),(890,1031),(891,1026)]}
f=lambda q:'M'+' L'.join('%d,%d'%a for a in q)+' Z'
L=s.split('\n'); o=[]
for l in L:
    for k,q in R.items():
        if f'id="{k}"' in l:
            assert l.count(' Z"/>')==1
            l=l.replace(' Z"/>',' Z '+f([q[0]]+q[:0:-1])+'"/>')
            l+=f'\n<path id="auto" class="rm-s-wall" data-layer="walls" d="{f(q)}"/>'
    o.append(l)
open(p,'w').write('\n'.join(o))
