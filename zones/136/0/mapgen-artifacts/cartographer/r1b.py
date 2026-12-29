import json
O=[(-1,-3),(1,-3),(3,-1),(3,1),(1,3),(-1,3),(-3,1),(-3,-1)]
q=lambda x,y:'M'+' L'.join(f'{x+a},{y+b}' for a,b in O)+' Z'
p='out/drawing.svg';s=open(p).read();assert s.count(q(977,1230))==2
open(p,'w').write(s.replace(q(977,1230),q(979,1231)))
H=json.load(open('out/handoff.json'))
H=[e for e in H if e['id'] not in('ledge-west','ledge-tower-2','ledge-south-west')]
for e in H:
    if e['id']=='small-drops': e['text']='Left out: curved snow drifts about 4 yalms high and 10 long in the east, and boulders.'
    if e['id']=='data-ends': e['text']+=' One short piece near (662, 1376) is left out too, as nothing beside it is in the data (F005).'
dr=['decorator','reviewer']
H+=[{'id':'holes','for':dr,'text':'Three shafts in the snow at (907, 1157), (1061, 939) and (979, 1231) are drawn as holes people can drop through; each comes out in the cliff face below (F006). They are 2 px wide in the data and drawn about 6 px wide, so that the fill shows. The third is moved about 1 px south-east, clear of the cliff line. No arrow.'},
{'id':'high-ground','for':dr,'text':'Three ledges in the brief\'s table of floor nobody walks have no floor here: (864, 865) to (890, 937), (1082, 825) to (1133, 886) and (881, 1289) to (923, 1376). Each opens flat into high ground that stays out (F004). Their cliff lines stay.'},
{'id':'tower-2-end','for':['reviewer'],'text':'The last bit of the covered flight lies under the cliff edge, so the cliff line crosses it.','meant':True,'applies_to':{'box':[1100,880,1108,891]}}]
json.dump(H,open('out/handoff.json','w'),indent=1)
R=[('F004','fixed','All three ledges open flat into high ground that stays out, so floor-2, floor-3 and floor-4 are gone. The lines beside them are as they were.',['floor-2','floor-3','floor-4']),
('F006','fixed','Each shaft is a small closed outline with data-hole="1", and floor-1 has a hole there. They are about 6 px wide, so that the fill shows. The third stands at (979, 1231), about 1 px south-east of its true place, as it touched the cliff line. Cliff lines unchanged, no arrow.',['wall-85','wall-86','wall-87','floor-1']),
('F002','fixed','Both stubs are gone. wall-43 is now part of wall-40 and wall-49 part of wall-47, each one line round the bend.',['wall-40','wall-42','wall-43','wall-47','wall-48','wall-49']),
('F005','fixed','wall-27 is removed. Its joins lie outside the data, as with the cliffs farther west.',['wall-27'])]
json.dump([dict(id=a,reply=b,text=c,changed=d) for a,b,c,d in R],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace('round r0\n\nFirst drawing. There were no remarks and no findings.','''round r1

There were no remarks. Four findings, all fixed:
- F004: the three ledges with a straight end have no floor any more.
- F006: the three shafts are drawn as holes.
- F002: the two stubs are gone; the lines there are joined.
- F005: the lone line in the south-west is gone.''')
a=r.index('- Three ledges in');b=r.index('- Snow drifts, boulders')
r=r[:a]+"- Three ledges in the brief's table of floor nobody walks have no floor: (864, 865), (881, 1289) and (1082, 825). They open flat into high ground that stays out (F004).\n- The hole at (979, 1231) stands about 1 px off its true place, clear of the cliff line.\n"+r[b:]
a=r.index('- Whether those three');b=r.index('- The coast north')
r=r[:a]+r[b:]
open('out/report.md','w').write(r)
