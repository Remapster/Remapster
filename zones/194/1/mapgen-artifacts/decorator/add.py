import json
p='out/decor.svg'; s=open(p).read()
def put(g,lines):
    global s
    i=s.index('<g id="%s"'%g); i=s.index('\n',i)+1
    s=s[:i]+''.join(l+'\n' for l in lines)+s[i:]
def st(id,x1,y1,x2,y2): return f'<path id="{id}" class="rm-s-stair" data-layer="stairs" d="M{x1},{y1} L{x2},{y2}"/>'
put('south-stairway',[st(f'stair.south.{k+1}',986,y,998,y) for k,y in enumerate(range(648,699,5))])
put('entrance',[st(f'stair.east.{k+1}',x,602,x,614) for k,x in enumerate(range(1030,1081,5))])
L=[]
for r,v in (('north',762),('middle',800),('south',838)):
    for side,xs in (('west',(1003,1007)),('east',(1045,1041))):
        for k,x in enumerate(xs): L.append(st(f'stair.platform-{r}-{side}.{k+1}',x,v-2,x,v+2))
put('central-hall',L)
open(p,'w').write(s)
q='out/labels.json'; d=json.load(open(q)); l=d['labels'][0]
l['label']['wrap']=480
l['note']='gamemap: printed at (1502, 602), on one line; exits.json: the zone it leads to'
json.dump(d,open(q,'w'),indent=2)
