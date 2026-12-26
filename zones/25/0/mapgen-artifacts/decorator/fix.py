s=open('scratch/gen.py').read()
def R(a,b,c=1):
    global s
    assert s.count(a)>=1,a
    s=s.replace(a,b)
R('data-layer="landmarks" class="rm-f-paper" d="{f([q(0','data-layer="decorations" class="rm-f-paper" d="{f([q(0')
R('id="bridge.ropes" data-layer="landmarks"','id="bridge.ropes" data-layer="decorations"')
R('id="bridge.planks" data-layer="landmarks"','id="bridge.planks" data-layer="decorations"')
R('{pth(P["floor-19"])}','{pth(list(Polygon(P["floor-19"]).buffer(-1.6,join_style=2).simplify(.5).exterior.coords)[:-1])}')
R('L1538,1473','L1536,1475')
R("# lookout","add('cascade-edellaine','<use id=\"waterfall\" data-layer=\"decorations\" href=\"#rm-waterfall\" x=\"759\" y=\"550\" width=\"24\" height=\"40\"/>')\n# lookout")
R('abs(a-x)<24 and abs(b-y)<32','abs(a-x)<32 and abs(b-y)<36')
R('for TOL in (.1,14)',"for TOL in ((.1,14) if a in('beach','sacrarium-valley') else (.1,5))")
open('scratch/gen.py','w').write(s)
l=open('scratch/lab.py').read()
a=l.index("E={");b=l.index("def w(")
l=l[:a]+'''E={'z0p0':([1464,838],15,14,84,[118,30]),'z0p2':([1431,1097],8,18,52,[92,16]),'z0p4':([1462,1238],12,14,52,[88,18]),'z0p6':([1010,496],0,14,52,[88,2])}
for l in L['labels']:
    an,ang,gap,ln,off=E[l['id'][-4:]]
    l['anchor']['map']=an; l['arrow']={'angle':ang,'gap':gap,'length':ln}
    l['label'].update(offset=off,wrap=420); l['note']+='; the arrow starts where the drawn road ends'
'''+l[b:]
l=l.replace("'Sea of Zafmlug'","'Sea\\\\nof\\\\nZafmlug'").replace(',110,',',200,')
open('scratch/lab.py','w').write(l)
