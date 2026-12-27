import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The regeneration ticket is carried out: Sea of Shumeyo stands in sea lettering on three lines between the grid lines, on coloured water, and the three pits are still ponds. Each Pso'Xja tower has one arrow and its own name, all exits can be reached, and the three open findings are fixed. One low blemish is left for compose: the way past the gate of Fei'Yin is a pale box with a hard end."
d['remarks']={"decorator:psoxja-one-arrow":"followed: six towers, six names, one straight arrow each and no leader; the tails start 18 or 21 px from the tower's middle, the heads lie on bare paper near their names, and no name is shared or touches a line"}
d['new']=[{"role":"compose","cell":"J-4/b4","box":[1238,530,1259,568],"ids":["floor-8"],"severity":"low","category":"design","title":"The way past the exit to Fei'Yin is a pale box with a hard end","text":"Past the exit, floor-8 is drawn from y 567 to 532 in one even pale tone. It ends in a straight edge at y 532, its floor meets floor-7 with a visible seam at y 567, and its two sides have no lines, while the walls wall-tc509c and wall-tb7650 are cut off square at about y 566. E-02 asks that the floor goes on without a seam, that the sides go on as the walls, and that all of it fades out at the open end. The way to Xarcabard (F-6) shows it right. A likely cause is that natural ground, floor-9, lies on three sides of this way; the cartographer says in F010 that neither ground under the way nor data-covered helped. Right: the two side lines and the pale floor run on from the exit and fade softly into the ground before y 532."}]
d['changes']=[
{"id":"F008","status":"fixed","why":"The leader is gone and the one arrow starts at about (1004,1051), north of the covered way; both dashed sides show. Its head lies on bare paper under the name."},
{"id":"F009","status":"fixed","why":"The leader is gone. One arrow goes south from the tower, crosses only the cliff below it, squarely, and ends above its name."},
{"id":"F010","status":"fixed","why":"The ground now reaches both sides of the way, x 1240 and 1257, so the wide bare box is gone. The hard end of the way itself is compose's and is a new finding."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 of map 111/0, regeneration ticket #358

The map has what the ticket asks: Sea of Shumeyo is in sea lettering on three lines, clear of the grid lines and on coloured water, and the three pits are still ponds. The six Pso'Xja towers have one arrow each, as the feedback asks. The three open findings are fixed. One new finding, low, for compose.

## What I am unsure of

- **The way past the gate of Fei'Yin.** It is a pale box with a hard end. I gave it to compose, because the cartographer tried two ways round it without success. I did not look into the cause myself.
- **The long arrows.** Those of the middle and east towers cross several cliffs and terraces. The feedback allows it, so it is no finding, but the middle one could be read as a way north. The editors may want to look at it.
- **The ponds.** The texture shows dry, dark pits. They wait for the answer in #350.
- **High ground nobody reaches.** The game map outlines it at several places; this map leaves it out, as the handoffs say.
- **The drops.** I read only part of the tool's long list. The cell pictures show the cliffs lined, and most of the entries I read have a drawn line 2 to 6 yalms off.
""")
