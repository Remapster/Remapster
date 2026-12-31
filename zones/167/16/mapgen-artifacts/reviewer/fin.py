import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage'].update({
"H-10":"round chamber's south half: pond green up to its line, both south mouths open between their frames, corridors join",
"I-10":"corridor open past wall-44 and wall-45, corner joins",
"H-11":"corridor to the south square room open, corner joins",
"I-11":"south square room closed all round, open west into its corridor",
"H-8":"corridors and the square room open, doorways at wall-46 and wall-47 open; the room's narrow gutter with water is not drawn: new low finding",
"I-8":"dead-end corridor and the west square room match the game map and are open; the room's gutter with water is not drawn, same finding as H-8"})
d['summary']="The map is complete and every way is open. All 13 basins are now ponds, green right up to their lines, with the walkways and footbridges between them left as floor, so the change the ticket asks for is there. One blemish is left: the two narrow gutters with shallow water in the square rooms at H-8 and I-8 are plain floor."
d['remarks']={"cartographer:hollows-with-water":"followed"}
d['new']=[{"role":"cartographer","cell":"H-8/d4","box":[1050,1040,1070,1073],"ids":["wall-tc6207","wall-te31d5"],"severity":"low","category":"missing",
"title":"The gutters with water in two square rooms are drawn as plain floor",
"text":"The brief's table of hollows with water lists a gutter in the square room at H-8, about (1050, 1049) to (1069, 1072), and one in the square room at I-8, about (1178, 1046) to (1194, 1062): shallow water 2 yalm under the floor. The height map shows both, mg view shows a walled trench, and stops.geojson has unseen walls along both, so people walk round them and cross only at the slabs. W-12 asks for each hollow of that table to be a pond; the map shows open floor from wall to wall. hollows-with-water names only the 13 deep basins and does not speak of these two. The handoff gutters-left-out leaves them out because they are only 3 px wide and two wall lines would close up over them, and asks the editor. That reason is fair at true width. If the editor wants them, right would be one closed line round each, about 6 px wide like the ponds in the halls at H-7, with no floor inside, the slabs beside its ends left open, and the pond colour from the decorator. Until the editor answers, leaving them out is acceptable. Not meant: the gutters of the corridors, about 1 yalm deep and walked through, and the short ends outside the rooms' walls. Also in: I-8."}]
d['changes']=[]
json.dump(d,open(p,'w'),indent=1)
r=open('out/report.md').read()
i=r.index('## Routes'); j=r.index('## Checks')
routes=r[i:j].replace(' Walked again in r1.','').replace(' raised in r0 (F004)','').replace('open between the pits','open between the ponds')
open('out/report.md','w').write("""# Review of 167/16, Bostaunieux Oubliette, regeneration ticket for hollows-with-water

First review of this run (r0), all 28 cells. The remark hollows-with-water is followed: all 13 basins have a closed line without a pit mark, no floor inside, and the pond colour right up to the line. No brown pit is left. The red one-way arrow of the last run is still at the exit to West Ronfaure. One new finding, low: the gutters with shallow water in the square rooms at H-8 and I-8 are not drawn.

"""+routes+"""## Checks

- reach, labels, leaders and decor-check are clean.
- lint flags the free ends of the cross walls at their doorways and of the door frames at the chamber mouths, and six cross walls 3 px long: all meant (cross-walls, mouth-jambs).
- doors flags 25 trap doors: a trap floor is plain floor (R-07).
- drops flags the gutters of the two square rooms (the new finding) and steps of about 1 yalm in the sunken floors and at the chamber mouths, left out on purpose (gutters-left-out).
- gone.md lists only the old brown fills of the two ponds in the oval: the wanted change.
- stops.geojson has unseen walls round the ponds and gutters. None lies across a drawn way.

## Unsure

- For the editor: should the two gutters at H-8 and I-8 show as water? W-12 asks for every hollow of the brief's table, but they are only 3 px wide, the game map has none, and hollows-with-water does not name them. I raised it as low, so it does not send the map back.
- The other small rows of that table (2 to 3 square yalms, at H-9, H-10, J-10 and K-7) and the short gutter ends at H-8 and I-8 are not raised: they lie at or outside the walls, or are too small to draw.
- The smaller pond of each pair in the halls, at H-7 and G-8, is nearly all line: about 3 by 1 px of green shows. The remark keeps the lines in their place and size.
- In the crossing room the ponds are drawn up to the walls, about 3 px wider than the data, over a ledge too narrow to show (crossing-ponds-widened). I took that as right.
- That the basins hold water is taken from the floor data and the remark; the 3D view does not show it.
- The red arrow at E-10 is the smallest size allowed and easy to miss at normal size.
""")
