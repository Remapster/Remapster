import json
CR=["cartographer","reviewer"]
def e(i,f,t,b): return {"id":i,"for":f,"text":t,"applies_to":{"box":b}}
json.dump([
e("bridge-over-hall",CR,"The wooden bridge (12.4 yalm) crosses the hall from the west tunnel to the east tunnel, over floor at 0 yalm. The bridge trim shows it, the under trim shows the floor below. Only its thin posts stand on that floor: they are no walls.",[232,245,264,252]),
e("walkway-under-middle-deck",CR,"Under the middle deck (20.1 yalm) a walkway with timber portals joins the west and the east deck, at about 14 yalm. Its floor shows in the under trim only, from about x 245 to 250, y 260 to 262.5. The preview has no wall lines along its two sides: draw them from the picture, as walls under other floor, and leave both mouths open. The game map does not draw it.",[244.5,259,251.5,263.5]),
e("under-trim-edges",["cartographer"],"In the under trim the middle deck, its top stairs and the tunnels are cut off part way: the stubs south of y 264, the piece of tunnel and landing at x 260 to 267, y 249 to 252, and the hole at x 245 to 249, y 257 to 260 are edges of the cut, not walls. Take these places from the bridge trim.",[232,249,267,270]),
e("north-part-on-map-17",CR,"The game map draws the hall on to about y 225, beyond the line at y 234. That northern part is not in this map's data: it is map 93/17, behind the three gates _kl4, _kl5 and _kl6. The north wall with its three gates is the edge of this map.",[233,224,263,236]),
e("gates-removed",CR,"The three wooden gates in the north wall are cut off above the floor; their sills and winch boxes remain. They are doors _kl4, _kl5 and _kl6 and passages to 93/17: leave the wall open there.",[236,233,259.5,235.5]),
e("rockfall-doors",CR,"Three piles of rock fill the tunnel at the doors _2ly (192, 296), _2lz (240, 280) and _kl0 (288, 280). The bridge trim removes them, since a door is an opening. The game map draws none of them.",[191,278,289,298]),
e("watchtowers",CR,"Two small wooden watchtowers on legs are removed, on the west deck (239, 260) and in the west chamber (198.5, 281). People walk between their legs, no way up was seen, and the game map does not draw them.",[197,258,240,283]),
e("sand-mounds",["cartographer"],"Four mounds of earth, about 5 yalm high with steep sides, lie between the gates. The preview traces the one at x 240 to 246 nearly whole and the others in part. The one at x 250 to 256 is its mirror image and needs the same line. The game map does not draw them.",[233,234,263,246]),
e("data-cuts",["cartographer"],"Straight ends of the floor at (216, 256), (200, 272) and (192, 296) are passages where the data is cut, not walls.",[191,255,218,298]),
],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Surveyor's report, 93/7 Ruhotz Silvermines, r0

There were no remarks and no findings.

## Trims

- **bridge**: the hall with its bridge and decks, and all tunnels. Everything more than 3 yalm over the floor is cut. The rockfall doors (3) and the watchtowers on legs (2) are removed: they stand on floor people walk on.
- **under**: the hall floor under the bridge, and the walkway under the middle deck that joins the two side decks. The game map does not show this walkway.

Marked as no floor: the outer tops of the tunnel roofs, the beams of the three gates, and the tops of the two watchtowers. The roofs lie 4 to 6 yalm over the tunnel floor and hid it.

## Cover

It passes: bridge 98.8 %, under 99.4 %, all floor 98.9 %. No patch of 20 square map units or more is left out. What is still hidden is mostly narrow strips under the slanting tunnel walls.

## Unsure

- Whether people can climb the four mounds between the gates. The data counts them as floor, so they stay.
- The watchtowers could be landmarks. They are removed because they hide floor and the game map does not draw them.
- The rockfalls are treated as doors that open, from their place at the doors in the data. Whether they open in every event was not checked.
- The game map draws the northern part of the hall, which belongs to 93/17 in the data. The map ends at the gates here.
- The wall lines of the walkway under the middle deck are missing in the preview, and one mound has none. The handoff says so.
""")
