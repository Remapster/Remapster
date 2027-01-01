import re
f='out/drawing.svg'; t=open(f).read()
def get(i): return re.search(r'<path id="%s"[^>]*? d="([^"]*)"/>'%re.escape(i),t)
def pts(d): return re.findall(r'-?\d+,-?\d+',d)
def line(i,p,pale=False): return f'<path id="{i}" class="rm-s-wall" data-layer="walls"{" data-unreached=%s1%s"%(chr(34),chr(34)) if pale else ""} d="M'+' L'.join(p)+'"/>'
def swap(i,parts):
    global t
    m=get(i); t=t.replace(m.group(0),'\n'.join(line(*x) for x in parts))
def ins(p,a,b,new):
    i=p.index(a); assert p[i+1]==b,(a,b); return p[:i+1]+[new],[new]+p[i+1:]
# F-4: door _pi5
p=pts(get('wall-ta7c77').group(1)); a,b=ins(p,'787,488','787,466','787,480')
swap('wall-ta7c77',[('wall-ta7c77',a),('wall-ta7c77.1',b,True)])
p=pts(get('wall-t8b3d9').group(1)); a,b=ins(p,'807,503','805,468','806,480')
swap('wall-t8b3d9',[('wall-t8b3d9',a),('wall-t8b3d9.1',b,True)])
t=t.replace('<path id="wall-t8bb45" class="rm-s-wall" data-layer="walls"','<path id="wall-t8bb45" class="rm-s-wall" data-layer="walls" data-unreached="1"')
# C-9: door _7i5
p=pts(get('wall-t18f58.1').group(1)); a,b=ins(p,'454,1144','421,1143','444,1144'); b,c=ins(b,'420,1160','460,1164','444,1162')
swap('wall-t18f58.1',[('wall-t18f58.1',a),('wall-t18f58.2',b,True),('wall-t18f58.3',c)])
# the floor gets the same points
for x,y,n in [('787,488','787,466','787,480'),('807,503','805,468','806,480'),('454,1144','421,1143','444,1144'),('420,1160','460,1164','444,1162')]:
    m=re.search(r'<path id="floor-1"[^>]*>',t); o=m.group(0); q=o
    for u,v in((x,y),(y,x)): q=q.replace(f'{u} L{v}',f'{u} L{n} L{v}')
    assert q!=o,n; t=t.replace(o,q)
for g,i,p in [('caverns-north','wall-3',['787,480','806,480']),('caverns-middle','wall-4',['444,1144','444,1162'])]:
    assert f'id="{i}"' not in t
    t=re.sub(r'(<g id="%s"[^>]*>\n)'%g,lambda m:m.group(1)+line(i,p)+'\n',t)
open(f,'w').write(t)
