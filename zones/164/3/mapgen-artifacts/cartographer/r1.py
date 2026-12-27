import re,json
s=open('out/drawing.svg').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r('<path id="floor-2" data-layer="context"','<path id="floor-2" data-layer="context" data-covered="no"')
r('L794,974 L794,957 L796,957 L796,960 L794,960"','L794,974 L794,960"')
r('M806,960 L804,960 L804,957 L806,957 L806,974','M806,960 L806,974')
r('M1042,866 L1035,873 L1044,882 L1049,877 L1053,882 L1056,879 L1060,874 L1058,867 L1067,858 L1062,853 L1054,862 L1048,861 Z"/>',
 'M1042,866 L1035,873 L1044,882 L1049,877 L1053,882 L1056,879 L1054,875 L1049,869 Z"/>\n<path id="floor-900" data-layer="floor-L1" class="rm-f-floor_field" d="M1042,866 L1049,869 L1054,875 L1056,879 L1060,874 L1058,867 L1067,858 L1062,853 L1054,862 L1048,861 Z"/>')
n=max(int(x) for x in re.findall(r'id="[a-z]+-(\d+)"',s) if x!='900')+1
s=s.replace('floor-900','floor-%d'%n); open('out/drawing.svg','w').write(s)
R=[("F001","floor-2 now has data-covered=\"no\", so its sides are solid and fade out like those of floor-3.",["floor-2"]),
("F004","Same change as for F001: floor-2 has solid sides now, as on 164/2.",["floor-2"]),
("F005","The two jambs at gate _4k9 are gone. The opening is now as wide as the corridor, 12 px between the lines and about 9 px clear. The 3D view shows the gate filling nearly the whole width.",["wall-te88dc","wall-t3484d"]),
("F008","floor-6 is now the planks alone, laid. The ground behind them and the tunnel are a new piece, floor-%d, natural floor on the same level."%n,["floor-6","floor-%d"%n])]
json.dump([{"id":i,"reply":"fixed","text":t,"changed":c} for i,t,c in R],open('out/replies.json','w'),indent=1)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='platform': e['text']+=' Only the planks are laid floor; the rock behind them and the tunnel are natural floor on the same level.'
json.dump(h,open('out/handoff.json','w'),indent=1)
p=open('out/report.md').read()
p=p.replace('round r0','rounds r0 and r1').replace('No remarks and no open findings. The whole map is drawn new from the traced lines.','''## Round r1
- F001, F004: the way past door _4kv has solid sides now, like the one past _4k9.
- F005: the jambs at gate _4k9 are gone; the opening is as wide as the gate.
- F008: only the planks of the platform are laid floor; the rock behind them and the tunnel are natural floor.
- Nothing else changed.

The rest of this report is from round r0, when the whole map was drawn new from the traced lines.''')
p=p.replace('- Every door has its narrow opening.','- Every door has its narrow opening. The gate _4k9 is as wide as its corridor.')
open('out/report.md','w').write(p)
