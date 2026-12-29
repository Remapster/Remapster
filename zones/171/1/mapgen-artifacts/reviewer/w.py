import json
d={"format":"remapster-review-delta/1",
"summary":"The map follows the game's changes well: the boulders are gone, the decks of three chambers are drawn, and the shelf, loft and ramp of the middle chamber join and lie where the data has them. Every way can be walked, and the exit is right. Two blemishes are left: a deck edge with no line, and a passage that is dashed without need.",
"remarks":{},
"coverage":{
"S1":"Row 5: a low deck along the west side of the chamber, plain floor. Its edge is a step of about 1.1 yalm, only 2.7 yalm of it reaches 1.5, too short for a line. Rack and shed are furniture. Outline as the original.",
"S2":"Row 4: the boulder is gone, the deck has its line (drop about 2 yalm) and is open at its ramp in the north-east. The ledges meet the wall. Racks are furniture.",
"S3":"Rows 7 and 12: the bend south of the crossing follows the data, wider than the original at the corner and joined. The thin hook of the niche is the same on the approved original and there is floor data in it, so it stays. Sacks and posts are not drawn, rightly.",
"S4":"Row 10 and the exit: walls as the original, open at the exit, arrow at the end of the way. The deck's front at (1505, 1027) is a drop of 1.5 yalm with no line, see the finding on the middle chamber's deck.",
"S5":"Row 2: both boulders are gone, the deck's two sides are drawn and it is open at its ramp in the south-west. The two free ends lint names are the sides of that opening. Sheds and racks are furniture.",
"S6":"Rows 6 and 9: low decks with goods in the bays of the tunnel, their edges mostly steps of about 1.1 yalm; the parts behind the rock are no floor. Right to draw nothing.",
"S7":"Row 1: shelf, loft, press and ramp lie where the data has them, open to each other and at the ramp's foot; the shelf's dashed line is the rock below. The lower deck south of the press has an edge with no line, see the finding. Rows 8, 11 and 13 are low decks and goods, rightly not drawn.",
"S8":"The one-way arrow is gone for a reason: the plank ramp in the data and in 3D leads from the chamber floor up to the shelf, so the way goes both ways. The tunnel is as the original.",
"S9":"Row 3: the boulder is gone, the deck has its line (drop about 1.8 yalm), joined to the wall and open at its ramp in the east. Sheds and racks are furniture.",
"whole":"Beside the original only the listed places differ, and the passage at J-10, which is dashed here and solid there, see the finding. No other way, wall or water on the game map or in the texture is missing. The arrow points north and its name is the nearest to the tip. The 7 doors are open, as the ways are on the original."},
"new":[
{"role":"cartographer","cell":"I-9/d2","box":[1200,1108,1236,1138],"ids":["floor-1"],"severity":"low","category":"missing",
"title":"The lower deck of the middle chamber has no line at its tallest edge",
"text":"The wooden deck south of the wine press lies at 33.8 yalm, the chamber floor at 32.1. At its south-west edge, (1211, 1130) to (1220, 1135), the drop is 1.5 yalm over 6.7 yalm, and W-05 asks for a line; decks of much the same height in the other chambers have one. The handoff low-decks says most of this deck is hidden under the loft and the press, but the nest texture shows its south half open. Right: one built ledge along that edge (traced as wall-t90c2f), with the planks sloping down to the floor on both sides of it, at (1206, 1126) and (1227, 1133), left open. The east edge can stay out, as it runs right beside ledge-2. Also in: L-8, the front of the deck from (1501, 1028) to (1510, 1026), 1.5 yalm (traced as wall-t5fb16)."},
{"role":"cartographer","cell":"J-10/b3","box":[1238,1280,1264,1316],"ids":["floor-4"],"severity":"low","category":"design",
"title":"The passage to 171/3 is dashed, the one to 171/2 is not",
"text":"Past (1248, 1313) the sides of the passage are dashed. The approved original has them solid at the same place, and the other passage, at (1056, 992), is solid on both maps. In 3D the two are the same kind of rock tunnel, and no row of the brief's table lies here, so nothing explains the change. Right: solid sides that fade out, as on the original. data-covered=\"no\" on floor-4 does it, as floor-2 has it already (E-02)."}],
"changes":[]}
json.dump(d,open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 171/1

Two findings, both low, both for the cartographer. No finding sends the map back.

Unsure of:

- **Severity of the undrawn deck edge** (I-9, L-8). W-05 asks for a line. I kept it low, because people walk onto the deck by its ramps and a short line alone in the chamber explains little.
- **The way up the plank ramp.** The one-way arrow was taken out because of the ramp. The data and the 3D view support that; nobody tried it in the game.
- **The hook at the niche** (K-8, (1392, 996)). It is about 3 px wide and lies higher than the deck, so people may not get onto it. The approved original has it too, so I raised no finding.
- **The wine press.** Its ring is only 4 px wide and looks like a dot at normal size. The game map does not draw the press, so the editors may prefer it without the ring.
- **Why compose dashed the passage at J-10.** I saw only the result, not the reason.
""")
