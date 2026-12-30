import re,json
p='out/decor.svg'; s=open(p).read()
n=s.count('data-tree="canopy"'); s=s.replace('data-tree="canopy"','data-tree="tree-jungle"')
c=0
def f(m):
    global c; c+=1
    x,y,w,h=map(float,m.group(2,3,4,5)); k=w/60
    X,Y=round(x+30*k),round(y+54*k)
    r=lambda v:f'{round(v,1):g}'
    return f'{m.group(1)}href="#rm-tree-jungle" x="{r(X-21.5*k)}" y="{r(Y-45*k)}" width="{r(46*k)}" height="{r(48*k)}"'
s=re.sub(r'(<use id="tree-\d+" data-layer="decorations" )href="#rm-canopy" x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"',f,s)
def add(g,t):
    global s
    i=s.index(f'<g id="{g}"'); j=s.index('</g>',i); s=s[:j]+t+'\n'+s[j:]
def one(i,X,Y,a,K=.35): return f'<use id="{i}" data-layer="decorations" href="#rm-one-way" x="{X-44*K:.2f}" y="{Y-21*K:.2f}" width="{112*K:.1f}" height="{40*K:.1f}" transform="rotate({a} {X} {Y})"/>'
add('temple-east',one('one-way-temple-east',1229,1131,180))
add('temple-south',one('one-way-temple-south',1034,1325,-90))
add('exits','<path id="exit-arrow-yuhtunga-2" data-layer="decorations" class="rm-s-leader" d="M600,914 L556,914"/>\n<path id="exit-arrow-yuhtunga-2-head" data-layer="decorations" class="rm-f-label" d="M540,914 L556,907 L556,921 Z"/>')
open(p,'w').write(s); print(n,c)
p='out/labels.json'; d=json.load(open(p)); L={l['id'][-4:]:l for l in d['labels']}
def mv(k,off,why,wrap=None,length=None):
    l=L[k]; l['label']['offset']=off; l['note']+='; '+why
    if wrap: l['label']['wrap']=wrap
    if length: l['arrow']['length']=length
mv('z3gc',[0,72],'moved 8 px up so that the line with the map number clears the grid line at y 1728')
mv('z3ge',[-50,71],'name on one line, so that the line with the map numbers clears the grid line at y 1600',wrap=420)
mv('z3g8',[-130,-40],'moved left and up, clear of Mount Yuhtunga, so that the line with the map number clears the grid line at y 704; arrow 80 px long to stay near the name',length=80)
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False)
