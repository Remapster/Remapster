import json,re
fb=json.load(open('cartographer.feedback.json'))
t=next(r['text'] for r in fb['remarks'] if r['id']=='spire-ground-plain-floor')
t=t[t.index('through these points:'):t.index('. Draw the same line')]
pts=[tuple(map(int,m)) for m in re.findall(r'\((\d+), (\d+)\)',t)]
assert pts[0]==(1171,736) and pts[-1]==(1197,736); print(len(pts))
mid=''.join(f' L{x},{y}' for x,y in pts[1:-1])
s=open('out/drawing.svg').read()
def sub(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
sub(' L1168,725 L1171,736 Z M982',' L1168,725 L1171,736'+mid+' Z M982')
sub(' L1168,725 L1171,736"/>',' L1168,725 L1171,736'+mid+' Z"/>')
s,n=re.subn(r'<path id="floor-3".*?/>\n','',s); assert n==1
sub('d="M1440,742 L1440,749"/>\n','''d="M1440,742 L1440,749"/>
<path id="wall-15" class="rm-s-wall_built" data-layer="walls" d="M1171,736 L1179,736"/>
<path id="wall-16" class="rm-s-wall_built" data-layer="walls" d="M1189,736 L1197,736"/>
''')
sub('M618,877 L618,914','M618,877 L618,954')
s,n=re.subn(r'<path id="wall-9".*?/>\n','',s); assert n==1
open('out/drawing.svg','w').write(s)
