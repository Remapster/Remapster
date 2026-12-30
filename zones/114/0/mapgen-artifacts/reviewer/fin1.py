import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage'].update({"I-10":"cliffs join as before; clean","J-10":"cliff ends taper; clean","I-11":"name between the grid lines, clear of the cliff end wall-25; clean"})
d['summary']=("The ticket's wish is met: each number stands clear of walls, landmarks, names and grid lines, close to its own name. "
"The three exits under the desert have leaders to their mouths instead of arrows, and the pond's outline is soft. One blemish is new: the leader of the middle Quicksand Caves runs up beside its name instead of to it.")
d['new']=[{"role":"decorator","cell":"H-8/b2","box":[990,998,1013,1040],"ids":["exit.zone_line:z36a"],"severity":"low","category":"readability",
"title":"The leader of the middle Quicksand Caves runs past its name",
"text":"From the mouth at 1012,1040 the leader goes up to the left and ends at 990.6,998, about 12 px left of the Q, on open sand. It leans away from its name, so for a moment it seems to point at nothing; the name to its right is still the nearest. Right is an end just under the Q, still slanted and across the one wall wall-39, for example near 1022,1008, about 5 px under the Q's tail. The name and its number stay where they are."}]
d['changes']=[
{"id":"F002","status":"fixed","why":"Looked at F-9/d3 at zoom 10: the pond has soft bends, its edge covers the rim of the hole in floor-1, and no paper shows between water and sand."},
{"id":"F003","status":"fixed","why":"The name is wrapped to the right of the court. The pit ledge-3 is free, the letters stand about 11 px from ledge-4, clear of the court and the tunnel, and name and number lie between y 960 and 1088. The box check reports the empty corner under the first line, not letters."},
{"id":"F004","status":"fixed","why":"North-east: name and number lie between y 704 and 832, about 17 px over the arrow's tip. South: both lie between y 1344 and 1472, the tail of the p about 4 px over the line."},
{"id":"F005","status":"fixed","why":"The three arrows are gone and each name has a leader to its mouth in the sunken court, across one wall. The south leader starts at the corner of the mouth, as I had given it, and swings away from the dashed side. That the middle one runs past its name is a new, low finding."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
s=open('out/report.md').read()
r=s.index('## Routes'); u=s.index('## Unsure')
routes=s[r:u]
for a,b in [("The name is cut by a grid line: raised.","Name and number now clear."),("The arrows on the open sand mislead: raised.","Leaders now lead from the names to the gates; the one of Quicksand Caves runs past its name: raised, low."),("Arrow and grid line: raised.","A leader leads from the name to the gate, name and number clear.")]:
    assert a in routes; routes=routes.replace(a,b)
open('out/report.md','w').write('''# Review r1 of map 114/0, regeneration ticket

The ticket's wish is met: every number stands clear and close to its own name. F002 to F005 are fixed. One new finding, low, for the decorator: the leader of the middle Quicksand Caves runs up beside its name instead of to it.

This review looked at the 37 cells it was asked for.

'''+routes+'''## Unsure

- **Leaders for exits under the desert.** E-08 says this in a paragraph that begins with jungle tunnels. I read it as any tunnel under other floor, and the decorator followed. The north exit's tunnel also ends under open ground, but it keeps its arrow, as the game map prints one. An editor could settle both.
- **The south leader** is long, about 155 px across the sand. It is thinner than a wall and slanted, so I left it.
- **Middle court, H-8.** The data counts its floor as not reached. An earlier session saw a sand ramp up its east arm in the heights and in 3D, and the game map draws that end open.
- **Five sand pits** (ledge-1 to ledge-5). They have the fill of a hole (W-11), and people can drop in. The data shows no way out, so the brown of a pit (W-12) could be meant instead. I raised nothing.
- **Ground outside the cliffs.** The data has walkable ground there. The map ends at the cliffs as the game map does.

## Checks

- Reach: only the seven places that handoffs call meant. Decor: OK.
- Labels: only the middle Quicksand Caves is flagged, for its box; its letters are clear.
- Leaders: two flagged. The south one starts at the corner of its mouth, as asked. The middle one is flagged for that same box.
- Lint, doors and drops were not run again: drawing.svg has not changed since r0. There, I read the 40 tallest of 391 drops and relied on the pictures and the earlier review for the rest.
''')
