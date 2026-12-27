import json
p='out/review-delta.json'
d=json.load(open(p))
d['summary']="The centre block, the tower's outline and the steps of the four platforms are put right, and the rest of the map is unchanged and clean. The new ledge at the head of the spiral stairs is what F002 asked for, but the stairs go on up there to 157/8, so it closes a passage. How to draw that is a question for the editors."
d['coverage'].update({
 "J-9":"bay unchanged; the first step of platform 4 lies between its two sides",
 "I-10":"south bay unchanged, the steps' foot is open",
 "J-10":"three step lines up to platform 4, faint and square to the climb; clean"})
d['new']=[{"role":"compose","cell":"F-7/c1","box":[773,826,815,850],"ids":["ledge-5"],"severity":"medium","category":"wrong",
"title":"ledge-5 closes the stairs where they go on up to 157/8",
"text":"ledge-5 stands across the full width of the spiral stairs at y 832, from (775, 832) to (813, 832). The brief has the passage to 157/8 at that line, at (798, 832), 9.2 yalms wide. In the 3D view of the whole zone the steps run on across it without a break and climb over the south-west quarter; only in the view of this map alone, cut there, is it an edge. A player reads the solid line as the end of the stairs (E-01, W-04). F002 asked for the line, because without it the head seems to run level into the hall, about 12 yalms below; that is a fair point too. The cartographer cannot meet both: a floor on context lies unseen under the hall floor, and compose adds no walls there and does not fade those drawn by hand (F001). Right: compose draws the way past a passage over a lower floor of the same map, with its walls going on and fading out (E-02, E-03); then ledge-5 can go. Until then the editors choose between the ledge and an open head, for all the maps of the zone with such stairs, as F002 says 157/8 has the same ledge (Z-01)."}]
d['changes']=[
 {"id":"F001","status":"fixed","why":"The two square ends past the cut are gone with the arc: wall-tb4951 now ends at the head of the stairs and wall-t57898 on the hall's wall. That compose cannot fade a way past over lower floor is carried into the new finding on ledge-5."},
 {"id":"F002","status":"fixed","why":"Done as asked: ledge-5 runs from (775, 832) to (813, 832), wall-tb4951 ends at (813, 832), the arc over the flat floor is gone, the foot is open, and the hall's wall meets the stairs' wall at (777, 847). The cartographer is right that the stairs go on up across this line; that is a new finding for the editors, not a fault of this fix."},
 {"id":"F003","status":"fixed","why":"Four bowed sides meet in corners at (974, 974), (1074, 974), (1074, 1074) and (974, 1074), on the corner pillars of the data, and the floor is cut to the same line. I could not compare it with 157/8 itself, which is not in the sandbox."},
 {"id":"F004","status":"fixed","why":"The outline runs from 492 to 1556 both ways, so its middle is at (1024, 1024); shape whole, clear of the label."},
 {"id":"F005","status":"fixed","why":"Each of the four ways up has three faint lines between its two sides, on the stretch where the height rises from 95.6 to 97.9 yalms; the foot is open."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review of map 157/7 after the zone review

F001 to F005 are fixed. One new finding, medium, for compose, so it goes to the editors: ledge-5 closes the spiral stairs where they go on up to 157/8.

For the editors to decide:

- **The head of the spiral stairs.** F002 asked for the ledge at y 832, and it is drawn. In the view of the whole zone the steps run on across that line to 157/8, so it closes a passage (E-01). Without it the stairs seem to run level into the hall, about 12 yalms below. Both readings mislead; the way out is for compose to draw a way past over lower floor and fade it. The choice holds for every map of the zone with such stairs.

Unsure:

- **Match with the other maps.** 157/6 and 157/8 are not in the sandbox. That the centre block, the tower's outline and the ledge match theirs rests on what the zone review says.
- **The platform steps.** The height rises evenly and the 3D view shows them only faintly. In r0 I took the ways up for ramps. I accept the lines, also for the match with the other maps.
- **Free pillars.** Still not drawn, as on the game map, though each is over the 9 square yalms of W-08.
- **"Seventh Floor".** The label stays: the title says only "Map #4".

The checks: lint lists 8 loose ends, all at the open feet of the four platforms, which are right. The drops still listed are put down to pillars and posts, judged from the list and the pictures. Reach, doors, labels, leaders and decor-check are OK. Reach does not flag ledge-5.
""")
