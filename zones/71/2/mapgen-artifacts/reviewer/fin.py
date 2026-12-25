import json
p='out/review-delta.json';d=json.load(open(p))
d['coverage']['I-10']="mirrors G-10; door _jza open, passage ends as in the data"
d['coverage']['J-9']="both stair flights open at top and foot, clean"
d['coverage']['J-10']="south-east gallery corner and stair head, clean"
d['summary']="The map follows the game map closely, on the true positions of the data: four equal pits with stands, gallery, stairs and bridges, and one exit label. No wall closes a way and every corner joins. Two things are off: the sand floor of the pits is drawn as laid floor, and the drops have no shadow."
d['new']=[
{"role":"cartographer","cell":"G-7/c2","box":[877,852,928,940],"ids":["floor-1","floor-11","floor-21","floor-31"],"severity":"medium","category":"design",
"title":"The sand in the four pits is drawn as laid floor",
"text":"The middle of each pit is loose, sandy ground: the pit trim's texture shows it plain and speckled, without joints, inside a border of cut stone, and mg view at G-7 shows the same. floor-1, floor-11, floor-21 and floor-31 are rm-f-floor_built throughout, so the pits look like the stands. F-01 wants the floor colour to follow the ground. Right: rm-f-floor_field on the sand only, and laid floor on the stone border and the ramps. In the north-west pit the sand is about x 877 to 928, y 870 to 922, with two arms x 893 to 912 that reach y 852 in the north and y 940 in the south, where the gate lines lie. The other pits mirror it: x becomes 2061 - x in the east, y becomes 2048 - y in the south; check each in the texture. The walls round the pits stay built and where they are, and the edge of the sand needs no wall. Also in: G-8, G-9, I-7, I-9 (the four pits and their gate ways)."},
{"role":"compose","cell":"G-7/b2","box":[781,800,998,992],"ids":["wall-t909fa","wall-t6a874","wall-te9350","wall-t0765a"],"severity":"medium","category":"missing",
"title":"No drop has its shadow",
"text":"H-06 wants a soft shadow on the lower ground along the foot of every drop, in dungeons too. The layer shading.gen.drops in map.svg is empty. The gallery at 6 yalm ends above the stands at 0 along wall-t909fa and wall-t6a874, and the stands end above the pit's border at -1.4 along wall-te9350 and wall-t0765a; both drops have their wall line. The height tone does not tell the levels apart either, as the map has little height, so gallery, stands and pits all look level. Right: a shadow on the stands along the gallery's inner edge and a weaker one in the pit along its rim, none across the stairs. Perhaps compose misses the gallery because the brief's heights end at 0. Also in the other three squares: H-7, I-7, J-7, F-9, G-9, H-9, I-9, J-9."}]
# G-8 holds no sand: keep the list exact
d['new'][0]['text']=d['new'][0]['text'].replace("Also in: G-8, G-9, I-7, I-9 (the four pits and their gate ways).","Also in: G-9, I-7, I-9.")
for c in ("G-7","G-9","I-7","I-9"): d['coverage'][c]+="; the pit's sand has the colour of laid floor"
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0, map 71/2 (The Colosseum)

The drawing is close to the game map and sits on the data. All 25 cells were looked at. Two findings: the pits' sand as laid floor (cartographer), and no shadow at any drop (compose).

## Unsure

- **Sand**: the texture reads as sand or fine gravel; nothing in the data names it. The game map gives the pits no colour of their own.
- **Shadows**: the layer for them is empty. Why is a guess: the measured heights end at 0, so the gallery at 6 yalm may not count.
- **Exit**: Aht Urhgan Whitegate comes from the game map only. The brief lists no exit, and the label has no link.
- **Gate passages**: drawn as covered ways with a dashed line at the blind end. E-08 wants open mouths, but these ends are no mouths, and without the lines the pairs near y 1024 would look joined. Accepted. The brief would also allow rooms.
- **Stands beside the machines**: no way in was found. Drawn as plain floor, as on the game map; accepted.

## Checks

- lint: 16 loose ends, all fine: the ends of the stair walls at the way to the stands, and the ends of the wooden stands' sides, which the thin front line meets.
- doors: _jz7 and _jz8 are listed with no line, but both passages are open as wide as the others.
- reach: 26 islands, all covered by the handoff islands-meant. The reason holds: the gallery's edges cross the ways below, and a fence parts pits and stands.
- drops, labels, leaders and decor-check: nothing to raise. The 8 drops beside walked floor are the door leaves; those elsewhere that I looked at are machines and stalls.
""")
