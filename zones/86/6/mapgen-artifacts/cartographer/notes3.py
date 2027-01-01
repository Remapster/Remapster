import json
h=json.load(open('out/handoff.json'))
both=["decorator","reviewer"]
pond="M971,1004 L976,1001 L981,997 L983,994 L990,996 L997,999 L995,1005 L992,1011 L988,1013 L974,1013 L973,1006 Z"
new={"id":"pond-across-the-way","for":both,"applies_to":{"box":[970,993,998,1014]},
"text":"ticket-2026-12-31 and W-12: this hollow is a pond, as the brief's table Hollows with water has deep water here. The floor is left out of it. Decorator: fill it with rm-f-pond on the water layer, up to the wall lines: "+pond+" . It lies across the whole way from wall to wall, and people go through it. So its two shores, wall-1 and wall-2, are light landing lines and no walls; draw no second edge along them, and nothing that closes the way. This replaces the earlier entry floor-through-the-gap and the surveyor's no-water, which said to draw no water."}
h=[new if e['id']=='floor-through-the-gap' else e for e in h]
for e in h:
    if e['id']=='drain-mouth-left-out':
        e['text']+=" The brief's table Hollows with water has a point in this side hole too, (999, 994). It lies behind the wall, outside the drawn floor, so no water is drawn in it; the pond ends at the wall."
json.dump(h,open('out/handoff.json','w'),indent=2); open('out/handoff.json','a').write('\n')
open('out/report.md','w').write("""# Everbloom Hollow, map 86/6, round r0 of the regeneration ticket

## Feedback
- ticket-2026-12-31, carried out. The brief's table "Hollows with water" has two points here, (972, 1007) and (999, 994), both with deep water. The first lies at the west rim of the dark patch. The second lies in the northeast side hole, but its 85 square yalms are more than the 41 of the water in that hole, so it must take in part of the patch as well. So the patch counts as listed, and it is a pond now.

## Drawn
- The floor is cut out of the pond, (971, 994) to (997, 1013). What was floor-1 is now floor-1 northwest of it and floor-6 southeast of it.
- The pond fills the way from wall to wall. Its two shores, wall-1 and wall-2, are light landing lines (S-04), so no wall crosses the way. The cave walls are its other sides; they got three more points where the shores meet them, and moved by less than 1 px.
- The pond's colour is the decorator's: the handoff has the outline. Until then the pond shows as bare paper.

## Left as it was
- The northeast side hole stays behind the wall (F002), so its water is not drawn.
- The west side hole near (964, 1008) is not drawn: it lies above a step of about 3 to 4 yalm, and the game map leaves it out.
- The three short drops of 1.1 to 1.2 yalm at rocks have no line: people walk round them, and the game map draws none.
- All else is as in the last run.

## Unsure
- The 3D view and the game map show dry sand where the pond is. The pond rests on the floor data and W-12 alone; a look in the game would settle it.
- W-12 asks for a pond in each hollow of the table, and F002 for a wall straight past the northeast side hole. The drawing follows F002 there.
- F002 names nine other maps of the zone with the same side hole, and speaks of a pool beside it here. They may have the same pond; they are not in this sandbox.
""")
