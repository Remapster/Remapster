import re,json
p='out/decor.svg'; s=open(p).read()
# gone: Artisan Bridge gatehouse, arrows of moved exits
for i in ['gatehouse.artisan.north','gatehouse.artisan.south','arrow.z2xa.shaft','arrow.z2xa.head','arrow.z2xe.shaft','arrow.z2xe.head']:
    s,n=re.subn(r'<path id="%s"[^>]*/>\n'%re.escape(i),'',s); assert n==1,i
# road stops before the fort
a='L1347.5,1045.5 L1356,1057 L1365,1070 L1367,1071.5 L1381,1075.5 L1383.5,1075 L1395.5,1070 L1392.5,1064 L1382,1068.5 L1370,1065 L1362,1053 L1362,1053 L1353,1041 L1351.5,1040 '
assert s.count(a)==1; s=s.replace(a,'')
a='L1552,1043 L1545,1096 L1543,1102'
assert s.count(a)==1; s=s.replace(a,'L1552,1043 L1553,1049 L1552,1057 L1554,1069 L1550,1095 L1543,1102')
def stub(n,x,y,X,Y):
    import math
    L=math.hypot(X-x,Y-y); u,v=(X-x)/L,(Y-y)/L
    P=lambda a,b:'%.1f,%.1f'%(X-a*u-b*v,Y-a*v+b*u)
    return (f'<path id="arrow.{n}.shaft" data-layer="decorations" class="rm-s-leader" d="M{x},{y} L{P(14,0)}"/>\n'
            f'<path id="arrow.{n}.head" data-layer="decorations" class="rm-f-label" d="M{X},{Y} L{P(21,7.5)} L{P(15,0)} L{P(21,-7.5)} Z"/>\n')
def mv(i,dx,dy):
    global s
    m=re.search(r'<use id="%s"[^>]*/>'%re.escape(i),s); t=m.group(0)
    u=re.sub(r' x="([\d.]+)"',lambda k:' x="%g"'%(float(k[1])+dx),t)
    u=re.sub(r' y="([\d.]+)"',lambda k:' y="%g"'%(float(k[1])+dy),u)
    u=re.sub(r'translate\(([\d.]+),0\)',lambda k:'translate(%g,0)'%(float(k[1])+2*dx),u)
    s=s.replace(t,u)
mv('tree.1',54,20); mv('tree.3',-16,-14); mv('tree.7',3,-4)
head=lambda x,y,a:f'''<path id="arrow.{a}.shaft" data-layer="decorations" class="rm-s-leader" d="'''
def arrow(n,dx,dy,shaft,hd):
    f=lambda d:re.sub(r'([\d.]+),([\d.]+)',lambda k:'%g,%g'%(round(float(k[1])+dx,1),round(float(k[2])+dy,1)),d)
    return (f'<path id="arrow.{n}.shaft" data-layer="decorations" class="rm-s-leader" d="{f(shaft)}"/>\n'
            f'<path id="arrow.{n}.head" data-layer="decorations" class="rm-f-label" d="{f(hd)}"/>\n')
new=arrow('z2cc',29,-26,'M966,983 L957.5,991.5','M947.6,1001.4 L957.2,981.2 L958.2,990.8 L967.8,991.8 Z')
new+=stub('z2c8',1187,1449,1160,1438)
s=s.replace('</g>\n<g id="island" ',new+'</g>\n<g id="island" ')
# the closed fort square in J-7: paper, so it does not read as floor
s=s.replace('<g id="ruins" data-name="Ruins">\n','<g id="ruins" data-name="Ruins">\n<path id="tower.j7" data-layer="landmarks" class="rm-f-paper" d="M1258.5,931.5 L1278.5,931.5 L1278.5,950.5 L1258.5,950.5 Z"/>\n')
open(p,'w').write(s)

p='out/labels.json'; d=json.load(open(p)); L={l['id']:l for l in d['labels']}
for i in ('place.artisan-bridge',): d['labels'].remove(L[i])
def ex(i,off,al,va,wrap=320,arrow=None,leader=None,anchor=None,note=''):
    l=L['exit.zone_line:'+i]
    l['label'].update(offset=off,align=al,valign=va,wrap=wrap)
    if arrow: l['arrow']=arrow
    if leader: l.pop('arrow',None); l['leader']=leader
    if anchor: l['anchor']={'map':anchor}
    l['note']+='. '+note
ex('z2c0',[-192,0],'right','middle',225,note='Wrapped as the game map has it')
ex('z2c4',[-77,-135],'center','bottom',arrow={'angle':252.0,'gap':40,'length':84},note='Between two grid lines, arrow from the end of the drawn road, turned a little to leave room for the exits of the mounds')
ex('z2c2',[-20,360],'center','top',arrow={'angle':93.5,'gap':302,'length':50},note='Arrow from the end of the bridge')
ex('z2ck',[-192,33],'right','middle',arrow={'angle':170.0,'gap':92,'length':84},note='West of the mound, clear of Aged Arbor')
ex('z2ci',[114,-248],'center','bottom',anchor=[742,666],leader={'points':[[16,-16],[16,-200]],'shape':'straight'},note='Moved out north with a leader, as on the original')
ex('z2ce',[25,-277],'center','bottom',anchor=[889,825],leader={'points':[[-7,-7],[19,-35],[56,-175],[56,-235]],'shape':'straight'},note='No room on the downs: moved out north with a leader')
ex('z2ca',[182,-72],'left','middle',anchor=[1152,832],leader={'points':[[61,48],[70,46],[110,-20]],'shape':'straight'},note='Moved out to the sea, as on the original; the leader goes through the gate _2c4')
ex('z2cc',[24,79],'center','top',anchor=[881,1039],leader={'points':[[-9,9],[-9,40]],'shape':'straight'},note='One label for z2cg and z2cc, as on the original; the arrow of z2cc is in decor.svg')
ex('z2c6',[-79,96],'right','top',anchor=[1214,1279],leader={'points':[],'shape':'straight'},note='One label for z2c6 and z2c8, on the sea as on the original; the arrow of z2c8 is in decor.svg')
L['place.coveffe-barrows']['label']['offset']=[3,-2]
L['place.coveffe-barrows']['note']+='. 3 px off the road and the wall'
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False)
