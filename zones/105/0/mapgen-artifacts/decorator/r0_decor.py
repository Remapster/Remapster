import re,json
S=json.load(open('style/stencils.json')); S=S.get('stencils',S)
p='out/decor.svg'; t=open(p).read()
# trees: same foot, bare stencil
def tree(m):
    s=m.group(0); n=int(re.search(r'id="tree\.(\d+)"',s)[1])
    x,y,w,h=(float(re.search(rf' {a}="([\d.]+)"',s)[1]) for a in('x','y','width','height'))
    k=w/44; fx=x+22*k; fy=y+50*k
    mir='transform' in s
    if mir: fx=float(re.search(r'translate\(([\d.]+)',s)[1])/2
    v=1 if n in(1,3,4,6,7,9,11) else 2
    a=S[f'tree-bare-{v}']; j={1:(.92,.88,.9),2:(1.08,1.1,1.05)}[v][n%3]
    print(n,v,round(fx,1),round(fy,1),round(a['size_px'][1]*j,1))
    r=lambda q:f'{round(q,1):g}'
    return (f'<use id="tree.{n}" data-layer="decorations" href="#rm-tree-bare-{v}" x="{r(fx-a["anchor_px"][0]*j)}" y="{r(fy-a["anchor_px"][1]*j)}" '
      f'width="{r(a["size_px"][0]*j)}" height="{r(a["size_px"][1]*j)}"'+(f' transform="translate({r(2*fx)} 0) scale(-1 1)"' if mir else '')+'/>')
t=re.sub(r'<use id="tree\.\d+"[^>]*/>',tree,t)
t=re.sub(r'<path id="arrow\.z2x[ae]\.[^>]*/>\n','',t)
M=[('z2xa',914,835,'north-west',892,830),('z2xc',1138,840,'north-east',1160,835),('z2x8',722,680,'north-east',744,675),
('z2xm',545,828,'south-east',566,835),('z2xg',895,1020,'south-west',874,1027),('z2xe',990,955,'north-east',1012,950),
('z2xi',1204,1262,'south-east',1225,1269),('f7',797,834,'south-west',776,841),('g8',925,920,'north-west',903,915),
('h6',1078,730,'south-east',1099,737),('h8-east',1056,990,'south-east',1077,997),('h8-west',1024,1022,'south-west',1003,1029),
('e8',670,995,'south-west',649,1002),('j8',1250,985,'north-east',1272,980),('i9',1152,1122,'south-east',1173,1129)]
def use(i,st,x,y,extra=''):
    a=S[st]; return f'<use id="{i}" data-layer="landmarks" href="#rm-{st}" x="{x-a["anchor_px"][0]:g}" y="{y-a["anchor_px"][1]:g}" width="{a["size_px"][0]}" height="{a["size_px"][1]}"{extra}/>'
out=[]
for n,hx,hy,d,dx,dy in M:
    h=use(f'mound.{n}.hill','burrow-hill',hx,hy); e=use(f'mound.{n}.door','burrow-door-'+d,dx,dy)
    out+= [e,h] if d.startswith('north') else [h,e]
K=.4
for i,x,y,r in(('drop.plateau-south',748,751,90),('drop.plateau-east',814,660,0)):
    out.append(f'<use id="{i}" data-layer="decorations" href="#rm-one-way" x="{x-44*K:g}" y="{y-21*K:g}" width="{112*K:g}" height="{40*K:g}"'+(f' transform="rotate({r} {x} {y})"' if r else '')+'/>')
t=t.replace('<path id="arbor.trunk"','\n'.join(out)+'\n<path id="arbor.trunk"',1)
open(p,'w').write(t)
