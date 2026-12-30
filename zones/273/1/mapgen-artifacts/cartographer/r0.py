import json,re
p='out/drawing.svg'; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
# F008
r('''<path id="floor-19" class="rm-f-floor_field" data-layer="context" data-covered="no" d="M1322,1705 L1333,1718 L1336,1739 L1339,1742 L1350,1742 L1347,1730 L1347,1719 L1334,1704 L1314,1690 L1307,1688 L1307,1704 Z"/>''',
'''<path id="floor-19" class="rm-f-floor_field" data-layer="floor-L0" d="M1307,1688 L1314,1690 L1334,1704 L1347,1719 L1347,1730 L1350,1742 L1355,1747 L1350,1750 L1343,1747 L1336,1739 L1333,1718 L1322,1705 L1307,1704 Z"/>''')
r('<path id="ledge-8"','''<path id="wall-95" class="rm-s-wall_built" data-layer="walls" d="M1307,1688 L1307,1704"/>
<path id="wall-96" class="rm-s-wall" data-layer="walls" data-unreached="1" d="M1307,1688 L1314,1690 L1334,1704 L1347,1719 L1347,1730 L1350,1742 L1355,1747 L1350,1750 L1343,1747 L1336,1739 L1333,1718 L1322,1705 L1307,1704"/>
<path id="ledge-8"''')
# gateway to Outer Ra'Kaznar
r('d="M454,1005 L454,1015 L459,1023 L461,1033 L477,1038','d="M454,1005 L454,1015 L457,1019 L470,1036 L477,1038')
m=re.search(r'<path id="wall-tc6250".*?d="(.*?)"/>',s); d=m.group(1)
a,b=d.split(' L459,1023 L461,1033 ')
assert a.endswith('L454,1015') and b.startswith('L477,1038')
# one open line, from the south side of the gateway round to its north side? ends at (840,981) and (840,1002): two pieces
s=s.replace(m.group(0),'<path id="wall-tc6250" class="rm-s-wall" data-layer="walls" d="%s L457,1019"/>\n<path id="wall-97" class="rm-s-wall" data-layer="walls" d="M470,1036 %s"/>'%(a,b))
r('<path id="wall-1" ','''<path id="floor-21" class="rm-f-floor_field" data-layer="context" data-covered="yes" d="M457,1019 L431,1039 L444,1056 L470,1036 Z"/>
<path id="wall-1" ''')
open(p,'w').write(s)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='south-east-end':
        e['for']=['decorator','reviewer','editor']; e['applies_to']['box']=[1300,1680,1360,1756]
        e['text']="A palisade of tied logs shuts the way in the south-east at x 1307, from rock to rock (F008): wall-95. It never opens and no exit lies behind it. The tunnel behind goes on to about (1350,1750) and ends there in solid rock, as mg view from (1343,1740) shows, so its sides are pale and closed (F-03, E-01). The game map draws that piece in its floor colour and open at the end; an editor may want it otherwise. It needs no name and no arrow."
    if e['id']=='nothing-pale':
        e['id']='pale-only-south-east'
        e['text']=e['text'].replace("No line is marked as unreached, though","Only the tunnel behind the palisade in the south-east is marked as unreached. The rest is not, though").replace("the west chamber is entered by dropping at (635,924)","the west chamber is entered by dropping at (635,924) and has the exit to Outer Ra'Kaznar")
        e['applies_to']['box']=[400,440,1480,1760]
    if e['id']=='ways-past':
        e['applies_to']['box']=[858,466,1434,1320]
        e['text']=e['text'].replace("All ways past the exits are","The ways past the five exits with a zone line are")
h.append({"id":"outer-rakaznar-gate","for":["surveyor","decorator","reviewer"],"applies_to":{"box":[428,1012,480,1060]},"text":"The way to Outer Ra'Kaznar leaves the west chamber on its south-west side, through a gateway in a built stone front (mg view --of zone at 482,1008, yaw 225, height -24). The wall is now open there, from (457,1019) to (470,1036), with a short covered way of about 33 px to the south-west on context. The exit's name and arrow belong at this opening, about (463,1028), pointing south-west; the marker at (429,993) is set by hand and not exact. The game map draws the chamber closed there."})
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
json.dump([{"id":"F008","reply":"fixed","text":"The palisade is there in both views. wall-95, a built line, now closes the way along it from the north wall to the south wall, where floor-12 meets floor-19. The tunnel behind stays, as a part nobody can reach: its sides are paler. mg view from (1343,1740) shows that it ends in solid rock at about (1350,1750), so it is now closed there and no longer fades out as a way that goes on.","changed":["floor-19","wall-95","wall-96"]}],open('out/replies.json','w'),indent=1)
