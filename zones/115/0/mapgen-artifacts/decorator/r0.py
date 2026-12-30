import re,json
p='out/decor.svg';S=open(p).read()
gone=['hill.'+i for i in 'v1 n1 n2 e1 w1 w2 s1 s2 s3 s4 s5 c1 c2 c4 c3'.split()]
for d in('northwest','southwest','east'): gone+=['tower.%s'%d,'tower.%s-lines'%d]
for i in gone:
    S,n=re.subn(r'<[a-z]+ id="%s"[^>]*/>\n'%re.escape(i),'',S);assert n==1,i
for d,x,y in(('northwest',816,536),('southwest',752,1368),('east',1216,1032)):
    S,n=re.subn(r'(<g id="%s-tower"[^>]*>\n)'%d,r'\1<use id="tower.%s" data-layer="landmarks" href="#rm-tower-horutoto" x="%d" y="%d" width="40" height="53"/>\n'%(d,x-20,y-50),S);assert n==1
open(p,'w').write(S)
p='out/labels.json';J=json.load(open(p))
def L(i): return next(l for l in J['labels'] if l['id']==i)
a=L('exit.zone_line:z37a');a['anchor']['map']=[816,530];a['label']['offset']=[56,-132];del a['arrow']
a['leader']={'attach':'bottom','points':[[16,0],[56,-40],[56,-84]],'shape':'straight','start':'dot'}
a['note']='exits.json: the exit label compose generates (rid:z37a>z5e1); the way in is the tower itself, so a leader runs to the middle of its foot (remark northwest-ruins-leader)'
b=L('exit.zone_line:z37c');b['anchor']['map']=[752,1362];b['label']['offset']=[-190,162];b['leader']['points']=[[-17,17],[-17,162]]
b['note']=b['note'].replace('to the round floor','to the middle of the foot of the tower')
c=L('exit.zone_line:z37e');c['anchor']['map']=[1216,1026];c['label']['offset']=[170,10]
c['note']=c['note'].replace('the field west of the stairs has no room','the field has no room by the tower').replace('to the tower','to the middle of the foot of the tower')
json.dump(J,open(p,'w'),indent=2,ensure_ascii=False);open(p,'a').write('\n')
