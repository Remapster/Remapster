import json
H=[
dict(id="basins",**{"for":["decorator"]},text="The five green pools have no floor: Hoaxmarsh, Rotmarsh, Luremarsh, Hexmarsh and the one south of the outpost. On the bank side the wall is their edge, so let the water run up to the wall line; a rim of 1 to 3 px between the measured water and the wall is bank, not floor. Only the side toward the open marsh needs a pond edge of its own."),
dict(id="exit-stubs",**{"for":["decorator","reviewer"]},text="Past each zone line the way is a straight piece of 34 px in the arrow's direction, as the game map draws it. In the data the ways bend on for another 60 to 170 px behind the zone line; that part is left out on purpose."),
dict(id="mounds",**{"for":["decorator","reviewer"]},text="The 28 small closed outlines in the mud are steep grassy mounds about 3 yalms high, which people walk round (W-05, W-08). The game map does not draw them. They are no holes and get no mark. Mounds under 30 square px (about 47 square yalms) are left out, as their outlines would be blots. So is one larger mound at (843, 1143): its outline made the mouth of the narrow way there look shut (F001)."),
dict(id="outpost-hut",**{"for":["decorator","reviewer"]},text="The outpost is one wooden house, drawn as a closed outline: it has a door on its northwest side, but the data has no floor inside and no room there, so nobody enters it (R-02). A wooden watchtower stands just northwest of it, near (1391, 724), with a short fence and crates; none of them is drawn.",applies_to={"box":[1384,712,1418,740]}),
dict(id="banks",**{"for":["reviewer"]},text="The walls stand on the banks round the low marsh, at a height of -23.3 yalms. The grass behind them counts as walkable in the data but is left out, as on the game map (the surveyor's bank-tops). So `measure.py drops` still lists many drops: the long ones, 9 yalms and more, are tree crowns, the stones of tile-gap-stones, bank tops and the ways past the zone lines; the shorter ones were not looked at one by one."),
dict(id="west-spur",**{"for":["reviewer"]},text="The short way west ends blind in the data too, and on the game map.",applies_to={"box":[772,804,828,856]}),
]
json.dump(H,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Pashhow Marshlands, 109/0, round r1

F001: fixed. The mound wall-t6f5a0 at the mouth of the western way is gone, and the floor runs on over its place. Nothing else in the drawing changed.

## What I drew
- One floor of natural ground, on level 0. Its wall follows the bank round the low marsh, taken from the height map at -23.3 yalms and simplified to whole px.
- The traced lines break up along the banks, so the long walls are new lines with ids of their own. `svgq.py diff --traced` therefore counts most traced lines as dropped, although the new walls run along the same banks.
- The five pools are cut out of the floor.
- The three exits are open, each with a straight piece of 34 px behind its zone line.
- 28 steep mounds in the mud and the outpost house, as closed outlines with traced ids.

## Left out on purpose
- The grass behind the banks, the hill southeast of Hexmarsh, piece P2 and the row of stones near (740, 1220), as the surveyor advised.
- Tree crowns, mounds under 30 square px, and the mound of F001.
- The bends of the exit ways past the zone lines.

## Unsure
- The mounds are not on the game map. If they clutter the map, their outlines and the holes in the floor can both go.
- The house has a door on its northwest side. The data has no floor inside and lists no room, so I drew it closed.
- The game map may sit off the data by some px, so all positions come from the data.
""")
