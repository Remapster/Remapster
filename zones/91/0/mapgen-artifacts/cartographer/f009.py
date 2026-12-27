import json
p='out/drawing.svg'; s=open(p).read()
W=[("wall-61","M839,1062 L847,1077"),("wall-tbad69","M982,825 L995,814"),("wall-62","M968,1227 L980,1240"),
("wall-63","M964,1469 L981,1469"),("wall-64","M1001,1478 L1011,1493"),("wall-65","M1041,1551 L1056,1561"),("wall-t5ce36","M857,1351 L870,1363")]
for i,_ in W: assert f'id="{i}"' not in s,i
def sub(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
anchor='<path id="wall-tabbe9"'
sub(anchor,''.join(f'<path id="{i}" class="rm-s-wall" data-layer="walls" d="{d}"/>\n' for i,d in W)+anchor)
sub('d="M66,556 L67,560 L81,559','d="M64,560 L81,559')
sub('L1280,1927 L1242,1969"','L1280,1927 L1242,1969 L1228,1984"')
open(p,'w').write(s)
ids=[i for i,_ in W]
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='coast':
        e['text']+=" New in this run: its two ends reach the edge of the map, at (64, 560) in the west and (1228, 1984) in the south, so the sea can follow it to the edge on both sides."
h.append({"id":"field-walls-added","for":["decorator","reviewer"],"applies_to":{"box":[836,810,1060,1564]},
"text":"Seven low field walls are new, for F009: (839, 1062) to (847, 1077); (982, 825) to (995, 814); (968, 1227) to (980, 1240); (964, 1469) to (981, 1469); (1001, 1478) to (1011, 1493); (1041, 1551) to (1056, 1561); (857, 1351) to (870, 1363). By F009, tree.25 and tree.32 stand on or at the last two: please move those trees a few px, and look at the trees near the other five."})
json.dump(h,open('out/handoff.json','w'),indent=2)
json.dump([{"id":"F009","reply":"fixed","changed":ids,"text":"All seven are drawn as short lines in the class of wall-t82e2c, at the length the height map shows. That makes the one at (857, 1351) to (870, 1363) a little longer than its traced line and than the finding gives. The walls drawn before are as they were. A search of the height map for thin raised lines of this kind found no other undrawn one. The handoff field-walls-added asks the decorator to move tree.25 and tree.32."}],open('out/replies.json','w'),indent=2)
r=open('out/report.md').read()
i=r.index('## What is drawn')
r='''# Rolanberry Fields [S], map 91/0: cartographer, r0

The drawing of the last run goes on, with two changes. There was no feedback.

## Changed in this run

- F009: the seven missing field walls are drawn. A search of the height map for thin raised lines like them found no other undrawn one.
- The ticket about the sea: the coast stopped 15 px short of the south edge of the map and had a small hook at the west edge. Both ends now reach the edge, so the sea can follow the coast there. The names of the water and the sea itself are the decorator's.

'''+r[i:]
r=r.replace("- The coast is read off the game map,","- The last 15 px of the coast in the south carry its line on: the game map's own line fades out there.\n- The coast is read off the game map,")
open('out/report.md','w').write(r)
