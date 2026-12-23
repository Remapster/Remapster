import re
s=open('scratch/build.py').read()
i=s.index("for q,w,i,x,y in [(RO"); j=s.index("both('ring',RI1",i)
s=s[:i]+"""def dpath(a,id,dd): add(a,f'<path id="wall-{id}" class="rm-s-wall_built" data-layer="walls" d="{dd}"/>')
for ids,head,tail,rx,ry in [(('t27ee1','td450f'),'999,722 986,722 978,714 966,714','966,950 978,950 988,942 1009,942',159,127),(('t978b8','t5e197'),'999,731 988,731 978,721 966,721','966,943 978,943 988,935 1009,935',153,120)]:
    dpath('ring',ids[0],d(head)+f' A{rx},{ry} 0 0 0 '+tail.replace(' ',' L'))
    dpath('ring',ids[1],d(mir(head))+f' A{rx},{ry} 0 0 1 '+mir(tail).replace(' ',' L'))
"""+s[j:]
s=re.sub(r"curve\(S,'1083,644.*","dpath(S,'t61410','M1083,644 A385,385 0 0 1 1059,1407')",s)
s=re.sub(r"curve\(S,'1083,683.*","dpath(S,'t609ed','M1083,683 A346,346 0 0 1 1059,1369')",s)
k=s.index("RO='999,722")
e=s.index("\n",k)
s=s[:k]+"""import math
_e=' '.join(f'{round(1024.8-159*math.cos(t))},{round(832-127*math.sin(t))}' for t in [math.radians(a) for a in range(60,-61,-10)])
RO='999,722 986,722 978,714 966,714 '+_e+' 966,950 978,950 988,942 1009,942'"""+s[e:]
open('scratch/build.py','w').write(s)
