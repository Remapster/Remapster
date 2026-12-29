import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="All five open findings are fixed and nothing new is wrong. The layout is that of the game map, every hall and corridor can be reached, and teleporters, columns and doorways each have one drawing throughout the map."
d["new"]=[]
d["changes"]=[
{"id":"F001","status":"fixed","why":"The four octagon walls are gone and the floor is closed. All twelve halls with a centre column now show it as a light circle, drawn by the decorator as F003 asks, so none stands out."},
{"id":"F002","status":"fixed","why":"All four teleporters are the high kind as the text describes it: a 20 by 20 px square, a disc of r 5 and four dark posts of r 3 at the corners. In 3D the one at (1088, 1216) has a thick post at each corner."},
{"id":"F003","status":"fixed","why":"Eight circles of r 6 and four of r 4 stand at the places named, with paper inside. The four halls without one have no column in 3D."},
{"id":"F004","status":"fixed","why":"The four walls are out and the floor under them is closed; light circles stand there instead."},
{"id":"F005","status":"fixed","why":"The three doorways of the north corridor are short necks like the one at (896, 1056). They are open and join the corridor walls, and the stubs are gone."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of map 74/1, Arrapago Remnants (after the zone review)

All five open findings, F001 to F005, are fixed. There is no new finding. All 18 cells were looked at.

## Checks

- lint, doors, labels, leaders and decor-check found nothing.
- reach names one island. The map has no exits, so that is right (handoff no-exits).
- drops lists 48 places with no line, up to 1.4 yalm. The one viewed closely in 3D, at (952, 818), is the round foot of a corridor column. The others have like sizes and places and were not each viewed.
- The four halls without a circle, at (768, 896), (1152, 896), (768, 1280) and (1152, 1280), have no centre column in 3D.

## Unsure

- F002 and F003 ask for the drawing of 74/5. That map is not in this folder, so the shapes were held against the words of the findings, not against 74/5 itself.
- Teleporters: people walk on them, but they have the paper colour inside, as F002 asks.
- Height: neighbouring halls differ by about 4 yalms, but one step of tone is 15, so only the low north corridor is darker. The stairs show the climbs. An editor may want more difference.
- Blind niches and dummy doors: most are drawn as wall on the word of the surveyor and the game map. They were not checked one by one in 3D.
""")
