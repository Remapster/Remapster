import re, math, xml.etree.ElementTree as ET
t=ET.parse('drawing.svg'); par={c:p for p in t.iter() for c in p}
ids={e.get('id'):e for e in t.iter()}
# gate: wall ends either side (as in drawing.svg), and the gate's middle if off the wall line
G={'2q0':((700,748),(700,757),'wall-56'),'2q1':((722,840),(727,849),'wall-58'),
   '2q2':((768.5,752),(768.5,762),'wall-121'),'2q3':((1088,875),(1088,885),'wall-127'),
   '2q4':((1013,1066),(1021,1059),'wall-129'),'2q5':((1434,1370),(1444,1370),'wall-131')}
s=open('out/decor.svg').read()
s=re.sub(r'<path id="gate-2q[^>]*/>\n','',s)
f=lambda v:('%.2f'%v).rstrip('0').rstrip('.')
for k,(a,b,w) in G.items():
    e=ids[w]
    while e.tag.split('}')[1]!='g' or e.get('data-layer') : e=par[e]
    g=e.get('id'); L=math.dist(a,b); u=((b[0]-a[0])/L,(b[1]-a[1])/L); n=(-u[1],u[0])
    end=0.5   # wall caps reach 1.5 px past their end point; the lines run 1 px along them
    out=''
    for i,c in enumerate((-2,2),1):
        q=[(a[0]+u[0]*t_+n[0]*(c+o),a[1]+u[1]*t_+n[1]*(c+o)) for t_,o in((end,-.75),(L-end,-.75),(L-end,.75),(end,.75))]
        out+=f'<path id="gate-{k}.line-{i}" data-layer="decorations" class="rm-f-ink" d="M'+' L'.join(f(x)+','+f(y) for x,y in q)+' Z"/>\n'
    m=re.search(rf'<g id="{g}"[^>]*>\n.*?(?=</g>)',s,re.S)
    if not m:
        s=s.replace('</svg>',f'<g id="{g}" data-name="{e.get("data-name")}">\n</g>\n</svg>')
        m=re.search(rf'<g id="{g}"[^>]*>\n.*?(?=</g>)',s,re.S)
    print(k,g,'free',round(L-3,1),bool(m)); s=s[:m.end()]+out+s[m.end():]
open('out/decor.svg','w').write(s)
