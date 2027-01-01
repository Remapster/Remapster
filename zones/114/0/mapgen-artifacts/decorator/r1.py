import json,re
A=[('drop.court-east',1052,1072,.4,0),('drop.gate-middle',1015,1039.5,.3,140),('drop.gate-cloister',977.5,1077.5,.3,-45)]
p='out/decor.svg'; s=open(p).read()
s=re.sub(r'<use id="drop\.[^>]*/>\n','',s)
t=''.join(f'<use id="{i}" data-layer="decorations" href="#rm-one-way" x="{x-44*k:g}" y="{y-21*k:g}" width="{112*k:g}" height="{40*k:g}"'+(f' transform="rotate({r} {x} {y})"' if r else '')+'/>\n' for i,x,y,k,r in A)
g='<g id="sunken-courts"'; a=s.index(g); b=s.index('</g>',a); s=s[:b]+t+s[b:]
open(p,'w').write(s)
p='out/labels.json'; d=json.load(open(p))
L={l['id'].split(':')[-1]:l for l in d['labels']}
def mv(k,x,y):
    l=L[k]; ox,oy=l['anchor']['map']; dx,dy=ox-x,oy-y
    l['anchor']['map']=[x,y]; l['label']['offset']=[round(l['label']['offset'][0]+dx,1),round(l['label']['offset'][1]+dy,1)]
    l['leader']['points']=[[round(a+dx,1),round(b+dy,1)] for a,b in l['leader']['points']]
mv('z36a',1008,1038); mv('z36c',973.5,1071)
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
