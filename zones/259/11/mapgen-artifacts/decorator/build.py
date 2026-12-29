import re,subprocess
s=open('drawing.svg').read()
def P(i):
    d=re.search(r'id="wall-%s"[^>]* d="([^"]+)"'%i,s).group(1)
    return re.findall(r'(\d+),(\d+)',d)
def ring(p): return 'M'+' L'.join(','.join(q) for q in p)+' Z'
def pair(a,b):
    a,b=P(a),P(b); assert a[0]==b[0] and a[-1]==b[-1] or a[0]==b[-1] and a[-1]==b[0] or print(a[0],a[-1],b[0],b[-1])
    r=b[::-1] if a[0]==b[0] else b
    return ring(a+r[1:-1])
W={}
def gap(a,b):  # the two outlines end on the same gate lines
    a,b=P(a),P(b)
    return ring(a+(b[::-1] if a[0]==b[0] or a[-1]==b[-1] else b))
W['north']=gap('td3079','t579a2')
W['southwest']=gap('t57a88','t4de4b')
W['south']=gap('tec829','t33413')
W['east']=gap('tfe942','tf5c61')
W['middle']=ring(P('t6ba0a'))+' '+ring(P('t9550c'))
W['pools']=' '.join(ring(P(i)) for i in('t63e12','teb58f','tc5a11','tfb6b8'))
def add(area,x): print(subprocess.run(['./mgpy','svgq.py','add',area,x],capture_output=True,text=True))
for k,d in W.items():
    add('north-hall' if k=='pools' else 'basins','<path id="water.%s" data-layer="water" class="rm-f-water" fill-rule="evenodd" d="%s"/>'%(k,d))
G={'west-gate':[(596,964,8,39),(596,1021,8,39)],'east-gate':[(1372,964,8,39),(1372,1021,8,39)],
 'southeast-gate':[(1324,1268,39,8),(1381,1268,39,8)],'south-gate':[(940,1396,39,8),(997,1396,39,8)]}
for a,rs in G.items():
    for n,(x,y,w,h) in zip('ab',rs):
        add(a,'<rect id="%s.%s" data-layer="landmarks" class="rm-f-paper rm-s-building" x="%d" y="%d" width="%d" height="%d"/>'%(a+'.bar',n,x,y,w,h))
