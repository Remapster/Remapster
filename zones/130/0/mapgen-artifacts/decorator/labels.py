import json,subprocess,copy
base={l['id'].split(':')[1]:l for l in json.load(open('exits.json'))['exits']}
cur={l['id'].split(':')[1]:l for l in json.loads(subprocess.run(['git','show','HEAD:out/labels.json'],capture_output=True,text=True).stdout)['labels']}
L,R,Ctr='left','right','center'
VP,SH,LA,HG="Ve'Lugannon Palace","The Shrine of Ru'Avitau","La'Loff Amphitheater","Hall of the Gods"
V2="Ve'Lugannon\nPalace";A2="La'Loff\nAmphitheater"
# id: text, align, x of that edge, y of the box's top, gap, length
P={
'z3me':(VP,L,1425,908,14,42),'z3ms':(V2,R,600,964,14,42),
'z3mg':(V2,L,1365,612,14,42),'z3mq':(V2,R,655,612,14,42),
'z3mk':(V2,L,1080,455,14,42),'z3mm':(V2,R,975,482,14,42),
'z3ma':(V2,L,1377,1222,14,42),'z3mw':(VP,R,680,1264,14,42),
'z3m6':(VP,Ctr,1024,1403,7,44),
'zlm0':(A2,L,1577,740,26,80),'zlm4':(A2,R,471,740,26,80),
'zlm2':(LA,Ctr,1024,345,28,96),
'z3my':(A2,L,1373,1380,26,80),'zlm6':(A2,R,675,1380,26,80),
'zlm8':(HG,Ctr,1024,1682,34,120),
'z3m0':("The\nShrine\nof Ru'Avitau",Ctr,1024,658,-42,44),
'z3mi':('',Ctr,1024,708,44,52),'z3mo':('',Ctr,1024,708,44,52),'z3mc':('',Ctr,1024,708,47,44),'z3mu':('',Ctr,1024,708,47,44)}
labs=[]
EX={'z3m8':('z3m6',(1097.2,1339),90.0,7,44),'z3m2':('z3m0',(947.8,1108.2),303.0,0,32),'z3m4':('z3m0',(1100.2,1108.2),237.0,0,32)}
WHY={'z3m0':'moved out above the ring: the name does not fit on or beside the dome; it names all seven ways into the shrine, whose arrows point at the dome',
'z3m6':'one name for both southern exits, 146 px apart (E-05)','z3mk':'above the outer island, clear of it and of the tower',
'z3me':'above the outer island, which stands right before the exit'}
for k,l in cur.items():
    t,al,x,y,g,ln=P[k]; l=copy.deepcopy(l); ax,ay=l['anchor']['map']
    l['arrow'].update(gap=g,length=ln); l['label']={'text':t,'align':al,'valign':'top','offset':[round(x-ax,1),round(y-ay,1)]}
    if '\n' not in t: l['label']['wrap']=520
    l['note']+='. '+(WHY.get(k) or ('arrow only: named by exit.zone_line:z3m0 (E-05)' if not t else 'placed at the arrow, between the grid lines'))
    labs.append(l)
for k,(o,a,ang,g,ln) in EX.items():
    l=copy.deepcopy(cur[o]); l['id']='exit.zone_line:'+k; l['anchor']['map']=list(a); l['arrow']={'angle':ang,'gap':g,'length':ln}
    l['label']={'text':'','align':'center','valign':'top','offset':[round(1024-a[0],1),round(708-a[1],1)]}; l['note']='brief: exit '+k+'. arrow only: named by exit.zone_line:'+o+' (E-05)'
    labs.append(l)
json.dump({'units':'px','labels':labs},open('out/labels.json','w'),indent=1,ensure_ascii=False)
