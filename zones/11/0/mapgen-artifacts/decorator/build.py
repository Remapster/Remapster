import re,json,subprocess
s=open('out/decor.svg').read()
def fresh(s,g,xml):
    return re.sub(r'(<g id="%s"[^>]*>\n)(.*?)(</g>)'%g,lambda m:m[1]+xml+m[3],s,flags=re.S)
def st(i,ls):
    return ''.join(f'<path id="stair-{i}-{k}" class="rm-s-stair" data-layer="stairs" d="M{a},{b} L{c},{d}"/>\n' for k,(a,b,c,d) in enumerate(ls,1))
H=lambda x0,x1,ys:[(x0,y,x1,y) for y in ys]
V=lambda y0,y1,xs:[(x,y0,x,y1) for x in xs]
w=lambda n:re.search(r'id="%s"[^>]* d="M([^"]*)"'%n,open('drawing.svg').read())[1].replace(' L',' ').split()
def AR(p):
    p=[tuple(map(float,q.split(','))) for q in p]
    return sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(p,p[1:]+p[:1]))
pts=[]
for n in('wall-104','wall-105','wall-106','wall-107'):
    for p in w(n):
        if not pts or pts[-1]!=p: pts.append(p)
if pts[0]==pts[-1]: pts.pop()
pond=f'<path id="water-hub" class="rm-f-pond" data-layer="water" d="M{" L".join(pts)} Z M{" L".join(w("wall-38")[:8] if AR(pts)*AR(w("wall-38")[:8])<0 else w("wall-38")[:8][::-1])} Z"/>\n'
s=fresh(s,'hub-cave',pond+st('hub',H(1050,1063,[1400,1404,1408])))
s=fresh(s,'north-east-cave',st('ne',H(1117,1127,[1037,1041,1045,1049])))
s=fresh(s,'west-landing',st('west',H(797,807,[1165,1169,1173,1177])))
s=fresh(s,'east-cave',st('ea',V(1318,1332,[1187,1191,1195])+[])+st('eb',H(1197,1207,[1332,1336,1340]))+st('ec',H(1193,1200,[1389,1393,1397]))+st('ed',H(1206,1213,[1389,1393,1397])))
def ow(i,X,Y,c,k,a): return f'<use id="{i}" data-layer="decorations" href="#rm-one-way" x="{X-c*k:.1f}" y="{Y-20*k:.1f}" width="{112*k:.1f}" height="{40*k:.1f}" transform="rotate({a} {X} {Y})"/>\n'
s=fresh(s,'hall',ow('drop-nw',1424,1283,56,.44,180)+ow('drop-sw',1427,1351,61,.34,127)+st('ha',H(1408,1416,[1290,1294,1298,1302]))+st('hb',V(1334,1345,[1409,1413,1417])))
open('out/decor.svg','w').write(s)
d=json.load(open('out/labels.json')); L={l['id']:l for l in d['labels']}
base='exits.json: the exit label compose generates; anchor moved to the end of the drawn road, so that the arrow starts there (E-05)'
def ex(k,an,ang,ln,gap,off,al,wrap=420,txt=None,zone=12,note=''):
    i='exit.zone_line:'+k
    l=L.setdefault(i,{'id':i,'type':'exit','style':'label.exit','link':{'zone':zone},'label':{'text':'Newton Movalpolos'}})
    l['anchor']={'map':list(an)}; l['arrow']={'angle':ang,'gap':gap,'length':ln}
    l['label'].update(offset=list(off),align=al,valign='middle',wrap=wrap); l['note']=base+note
    if txt is not None: l['label']['text']=txt
ex('z0b4',(544,438),225,60,10,(-66,-72),'right')
ex('z0b2',(612,1374),180,76,10,(-110,0),'right')
ex('z0b0',(588,1632),180,76,10,(-110,0),'right')
ex('z0b6',(1304,986),0,76,12,(112,0),'left')
ex('z0b8',(1400,1189),315,52,14,(64,-74),'left')
ex('z0ba',(1572,1276),45,76,16,(94,128),'left',320)
ex('z0be',(1257,1520),45,52,14,(64,46),'left')
ex('z0bg',(1192,1568),45,52,14,(64,64),'left')
ex('z0bc',(1503,1456),340,96,14,(0,-46),'left',320,'',note='; shares the name of z0ba (E-05), so it has no text of its own')
d['labels']=list(L.values()); json.dump(d,open('out/labels.json','w'),indent=1,ensure_ascii=False)
