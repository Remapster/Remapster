import re,json
p="out/drawing.svg";s=open(p).read()
new='<path id="ledge-1" class="rm-s-wall" data-layer="walls" d="M1471,1042 L1483,1044"/>\n'
assert 'ledge-1"' not in s
# the outer side and its floor get the point where the ledge ends
for i in ("floor-32","wall-80"):
    t=re.search(r'<path id="%s"[^>]*/>'%i,s)[0];assert t.count("L1482,1049 L1484,1039")==1
    s=s.replace(t,t.replace("L1482,1049 L1484,1039","L1482,1049 L1483,1044 L1484,1039"))
k=s.index('</g>',s.index('<g id="stairs-down"'));s=s[:k]+new+s[k:]
open(p,"w").write(s)
q="out/handoff.json";H=json.load(open(q))
for h in H:
    if h["id"]=="plateau-and-mud":
        h["text"]="Two grounds, one above the other: the plateau at about 3 yalm and the mud ways at about -1. The line between them is the steep bank, drawn at about half its height. It opens at the four stone ramps up to the grass (see ramps-to-plateau), the burrows, the stairways and the west exit, and is closed everywhere else. An earlier version of this entry said that there is no ramp; that was wrong."
    if h["id"]=="central-island":
        h["text"]="No bridge leads to this piece of plateau between the mud ways, in the data or on the game map. The way up is the stone ramp at (1304,870), on its east side. Its banks keep full strength, as they are also the sides of the mud ways."
H.insert(1,{"id":"ramps-to-plateau","for":["decorator","reviewer"],"applies_to":{"box":[1297,863,1312,877]},
"text":"The green of the mud leaves the four stone ramps free, as it does at the ramp in F-9. They are the ways from the mud up to the grass: J-7 (1299,865) to (1310,875), floor-47; J-7 (1235,929) to (1246,939), floor-48; K-7 (1377,931) to (1388,942), floor-49; E-10 (662,1232) to (672,1243), floor-50. Each is plain floor with two straight side edges; the bank is open at its top, and no line crosses the top or the foot. The mud floor already goes round them. They are ramps without steps: no stairs there."})
for n,b in (("j7-south",[1233,927,1248,941]),("k7",[1375,929,1390,944]),("e10",[660,1230,674,1245])):
    H.insert(2,{"id":"ramp-"+n,"for":["decorator","reviewer"],"applies_to":{"box":b},"text":"One of the four stone ramps up to the grass, see ramps-to-plateau: the green of the mud leaves it free."})
i=[h["id"] for h in H].index("stairs-down")
H.insert(i+1,{"id":"stairs-l8-drop","for":["decorator","reviewer"],"applies_to":{"box":[1465,1032,1490,1056]},
"text":"In the covered way at L-8 the ground coming from map 147/15 rises to a lip at -5.2 and drops 1.7 yalm to -6.9 on the south side. So people only come up from 147/15 here and cannot go back down, as the data marks. The ledge line ledge-1 runs across the way there on purpose (W-05). It needs the red one-way arrow (E-09), pointing south, across it at about (1477,1043)."})
json.dump(H,open(q,"w"),indent=2,ensure_ascii=False);open(q,"a").write("\n")
open("out/report.md","w").write("""# Beadeaux, map 147/1, round r0 of the regeneration run

## This round
- Remark ramps-to-plateau, done: the bank is open at the four stone ramps (two in J-7, one in K-7, one in E-10), at the coordinates given. Each ramp is plain floor with two side edges, and no line crosses its top or foot. The rest of the bank is closed as before. In the height map all four rise evenly from -1 to about 2 yalm, and the game map has its notches at the same places.
- The handoff said that there is no ramp. That was wrong, and is corrected. It now also says that the green of the mud leaves the four ramps free.
- Added without a remark: a ledge line across the covered stairway in L-8, as W-05 in the style guide names this place. The ground drops 1.7 yalm there on the way from map 147/15. The handoff asks the decorator for the red arrow.
- Nothing else in the drawing was changed.

## Looked for and not found
- More ramps: I searched the height map of all the mud ways for gentle slopes up to the grass. It shows these four, and the ramp to the islet in F-9 that was already drawn.

## Moved or left out on purpose, as before
- Three boulders that touch the rock face are left out of its line.
- The chamber behind door _43e is slightly smaller and further south, to stay clear of the bank north of it.
- Huts, boulders and the flat reed patches have no outline. The drops report still lists some of them, with the lips over the stairways' mouths.
- The map ends just before the zone line in the west; the flat land beyond it is only hinted at.

## Unsure
- The ramps are small: between their two side edges about 3 px of floor stay free. They look like the ramp in F-9.
- The way past the four stairways' ends does not fade out in the preview (E-03). Its dashed sides are drawn by hand, as compose adds none.
""")
