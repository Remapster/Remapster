s=open('scratch/build.py').read()
s=s.replace("if min(l.distance(b) for l in RL)<9 or min(l.distance(b) for _,l in W)<4: continue","""foot=Point(x,y);rd=min(l.distance(b) for l in RL)
            if rd<4 or min(l.distance(b) for _,l in W)<3: continue
            if any(p.contains(foot) for p in P.values()): continue
            if Polygon(pts(d_of('floor-1').split('Z')[0])).contains(foot) is False: continue""")
s=s.replace("abs(x-u)<34 and abs(y-v)<44","abs(x-u)<30 and abs(y-v)<40").replace("c=dx*dx+dy*dy\n","c=dx*dx+dy*dy+20*max(0,8-rd)\n")
s=s.replace("range(-30,31,2)","range(-40,41,2)")
s=s.replace("if best[0]>200","if best[0]>500")
open('scratch/build.py','w').write(s)
l=open('scratch/labels.py').read()
i=l.index("lab('bridge.bol")
l=l[:i]+'''lab('bridge.bolicevre','region','Lord Bolicevre Bridge',(1086,476),(1082,391))
lab('bridge.market','region','Market Bridge',(1412,506),(1518,395))
lab('bridge.great-jeuno','region','Great Jeuno Bridge',(1520,632),(1788,588))
lab('fountain.promises','place','Fountain\\nof Promises',(578,1186),(325,1039))
lab('fountain.partings','place','Fountain\\nof Partings',(540,1384),(287,1235))
lab('field.brutus','door',"Brutus's\\nField",(1300,1290),(1190,1199))
lab('field.dietmund','region',"Dietmund's Field",(779,1500),(779,1500))
lab('water.bastore-sea','water_name',"Bastore\\nSea",(1690,1560),(1690,1560))
B={d['id']:d for d in L['labels']}
def at(id,x,y,note=''):
    d=B[id];a=d['anchor']['map'];d['label']['offset']=[round(x-a[0],1),round(y-a[1],1)]
    if note:d['note']+='; '+note
at('bridge.bolicevre',936,540,'moved onto the land beside the bridge: only names of waters lie on water (N-06)')
at('bridge.market',1257,541,'moved onto the land beside the bridge (N-06)')
B['bridge.great-jeuno']['label']['text']='Great Jeuno\\nBridge'
at('bridge.great-jeuno',1462,754,'moved onto the land beside the bridge (N-06), wrapped as there')
at('fountain.promises',325,1040,'wrapped as there, with the same leader')
at('fountain.partings',287,1264,'wrapped as there, with the same leader; lowered clear of the grid line')
B['fountain.promises']['leader']={"points":[[-108,-146]],"shape":"straight","attach":"right","start":"dot"}
B['fountain.partings']['leader']={"points":[[-110,-120]],"shape":"straight","attach":"right","start":"dot"}
at('field.brutus',1317,1307,'wrapped, two types smaller and moved east: ledges run through the place there')
at('field.dietmund',657,1532,'moved just outside the field: its walls and ledges run through the place there')
at('water.bastore-sea',1690,1545)
def ex(z,a,ang,gap,ln,x,y,al,va):
    d=B['exit.zone_line:'+z];d['anchor']['map']=list(a);d['arrow']={"angle":ang,"gap":gap,"length":ln}
    d['label'].update(align=al,valign=va,offset=[round(x-a[0],1),round(y-a[1],1)])
ex('z322',(1086.5,332),270,8,70,1086.5,217,'center','middle')
ex('z326',(1467,416),300,22,84,1560,284,'center','middle')
ex('z324',(1790,500),335,8,84,1858,388,'center','middle')
ex('z320',(991,1856),135,10,70,922,1924,'right','middle')
ex('z328',(812.5,1730),95,8,52,806,1821,'center','middle')
ex('z32a',(446,1456),180,8,68,358,1446,'right','middle')
json.dump(L,open('out/labels.json','w'),indent=1)
'''
open('scratch/labels.py','w').write(l)
