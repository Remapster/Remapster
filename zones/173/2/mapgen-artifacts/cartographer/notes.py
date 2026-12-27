import json
p='out/handoff.json'; d=json.load(open(p))
d=[e for e in d if e['id']!='bridge-missing-in-layer']
for e in d:
    if e['id']=='rock-bridge':
        e['text']="A natural rock bridge crosses the hall here at about 4.8 yalms, from the north gallery to the south one, with the hall floor at -1.5 below it. It is floor-L1. The trim bridge shows it, the trim tunnel the floor below."
    if e['id']=='stream-openings':
        e['text']=("Two dry pits in the floor (wall-5 north, wall-t3089e south), 5 to 11 yalms deep, with a land bridge between them. Each is one closed line with data-pit=\"1\", and compose fills it: no fill, edge, water or red arrow by hand (W-12, E-09). "
        "The ticket (#350) asks for data-hole; W-12 names these two pits as its example and ranks before the ticket, and nobody walks at their bottom. "
        "The north pit's line is also the cave wall from (1701, 900) to (1730, 900): wall-t626de and wall-13 end on it. The south pit stops short of the south wall, with a narrow strip of rock between. The tunnel mouths north and south are left out.")
json.dump(d,open(p,'w'),indent=2); open(p,'a').write('\n')
open('out/report.md','a').write('''
# Run of 2026-12-27, round 0 (regeneration ticket #350)

- The two pits at the east end of the hall are now one closed line each, `wall-5` (north) and `wall-t3089e` (south), and compose fills them.
- They have `data-pit="1"`, not the `data-hole="1"` of the ticket. Style guide W-12 names these two pits as its example of a pit, and it ranks before the ticket. In the 3D view their bottom is bare rock, and the walkable data has no floor there.
- The north pit opens into the cave wall, so its line is the wall there. The wall was cut at (1701, 900) and (1730, 900): `wall-t626de` is the part west of it, the new `wall-13` the part east.
- No other closed line in the floor is a hole: the rest are pools and the rock between the passages.
- Handoff: the entry on the bridge missing in the surveyor's pictures is gone, as the trim `bridge` shows it now.
- Everything else is as it was.

Unsure:
- The south pit stops about 10 px short of the south wall, as in the texture map. On the game's map the two nearly touch.
''')
