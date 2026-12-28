import json,re
d=open('drawing.svg').read()
def P(i): 
    s=re.search(r'id="%s"[^>]* d="([^"]+)"'%re.escape(i),d).group(1)
    return [tuple(map(int,t.split(','))) for t in re.findall(r'-?\d+,-?\d+',s)]
def join(*ids):
    out=P(ids[0])
    if len(ids)>1:
        n=P(ids[1])
        if out[-1] not in (n[0],n[-1]): out=out[::-1]
    for i in ids[1:]:
        n=P(i)
        if n[0]!=out[-1]: n=n[::-1]
        assert n[0]==out[-1],(i,out[-1],n[0],n[-1])
        out+=n[1:]
    return out
def path(p):
    if p[0]==p[-1]: p=p[:-1]
    return 'M'+' L'.join('%d,%d'%q for q in p)+' Z'
pond='rm-f-pond'
ledge=P('ledge-1')
w=[('western-halls','water.west-pool',pond,join('wall-105','wall-36')),
 ('stream-hall','water.stream',pond,join('wall-107','wall-33','wall-108')+ledge[1:5][::-1][1:]),
 # wall-12 and the cave walls carry the lower pool from the ledge round the gully
 ('stream-hall','water.lower-pool',pond,join('wall-12','wall-109','wall-t6fb2e.3')+ledge[::-1][1:]),
 ('middle-caves','water.east-pool',pond,join('wall-102','wall-25')),
 ('lower-caves','water.south-pool',pond,join('wall-101','wall-16')),
 ('lower-caves','water.twin-pool-west',pond,join('wall-103','wall-18')),
 ('lower-caves','water.twin-pool-east',pond,join('wall-104','wall-20')),
 ('lower-caves','water.basin','rm-f-water',join('wall-106','wall-14'))]
s=open('decor.svg').read()
for a in dict.fromkeys(x[0] for x in w):
    els=''.join('<path id="%s" data-layer="water" class="%s" d="%s"/>\n'%(i,c,path(p)) for g,i,c,p in w if g==a)
    s,n=re.subn(r'(<g id="%s"[^>]*>\n)'%a,lambda m:m.group(1)+els,s); assert n==1
open('out/decor.svg','w').write(s)
L=json.load(open('labels.json')) if json.load(open('labels.json'))['labels'] else json.load(open('out/labels.json'))
E={x['id'][-4:]:x for x in L['labels']}
def st(k,an,ang,gap,off,al,va,wrap,note):
    e=E[k]; e['anchor']={'map':an}; e['arrow']={'angle':ang,'gap':gap,'length':84}
    e['label'].update(offset=off,align=al,valign=va,wrap=wrap); e['note']=note
st('z7k0',[1440,1204],324.0,80,[150,-148],'left','middle',400,'gamemap: printed at (1725, 981), once for both exits to this zone. They are 470 px apart, so each has its own name (E-05); this one stands lower, at the tip of its arrow, which points north-east as on the game map')
st('z7k2',[1551,752],0.0,46,[142,14],'left','middle',320,'gamemap: printed at (1725, 981), once for both exits to this zone. They are 470 px apart, so each has its own name (E-05); wrapped, as one line would run over the frame')
st('z7k4',[800,781],180.0,36,[-132,0],'right','middle',320,'gamemap: printed at (352, 776); moved right to stand at its arrow, which is where the game map has it')
st('z7k6',[1460,485],0.0,50,[146,0],'left','middle',320,'exits.json: the game map draws this way but prints no name; the arrow starts where the drawn way ends, going east')
json.dump(L,open('out/labels.json','w'),indent=1,ensure_ascii=False)
