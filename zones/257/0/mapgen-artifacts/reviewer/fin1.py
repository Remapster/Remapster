import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The map is nearly done. The arrow to Rala Waterways lies in its way, the castle road is a real road, the domes and the library are clean, and the aqueducts fade out. The round terrace on the ramp now shows under the tower, but two lines still shut its mouth. The rest is tone, which is compose's."
d["new"]=[
 dict(role="cartographer",cell="I-8/c3",box=[1137,1033,1162,1071],ids=["wall-t2baf0","ledge-te7ee9"],severity="medium",category="wrong",
  title="Two lines shut the mouth of the ramp's round terrace",
  text="People walk from the ramp into the round bay of floor-9 (x 1109 to 1149, y 1037 to 1067), and the decorator now shows it under the tower. Two lines still stand across the way in. First, wall-t2baf0 runs as a solid line over the mouth at x 1141, y 1037 to 1067. Right: open it there, or put that piece in walls-hidden; the rest of it stays as it is. Second, ledge-te7ee9 at x 1158 starts at y 1037, but the drop from the bay (11.5 yalm) to the ramp is only 0.3 yalm at y 1040 and 0.9 at y 1046, which people walk over; it passes 1 yalm at about y 1048 (1.4 at y 1052). The traced wall in walls.svg starts at y 1051. Right: the ledge starts at about y 1049, so the bay is open to the ramp north of it."),
 dict(role="compose",cell="N-8/c3",box=[1811,1020,1886,1076],ids=["floor-10","floor-11"],severity="low",category="design",
  title="The castle road's fade starts with a step of tone",
  text="floor-10 is near white from its height, and floor-11, the piece in context that carries the road on past x 1811, has the plain tone, so a hard edge stands across the road where the fade should begin. The cartographer cannot set this in the drawing. Right: a piece in context starts in the tone of the floor it goes on from, and fades from there."),
]
c=lambda i,s,w:dict(id=i,status=s,why=w)
d["changes"]=[
 c("F001","fixed","The arrow runs from x 712 to 744 between the dashed lines, and the leader's dot sits on the quay before the mouth. The street is free of it."),
 c("F002","fixed","The fill leaves out the bay: its floor and dashed edge show inside tower and dome, and the tower's side is dashed over the mouth. What still shuts the mouth are two lines of the cartographer's, raised as a new finding for that role."),
 c("F003","fixed","The road has one floor and walls from the esplanade to x 1811, the cut at y 812 is gone, and the parapets in the 3D view run along the same course. The step of tone left at x 1811 is compose's and has its own finding."),
 c("F004","fixed","Both outer walls lie on the tower bases' edge and leave clear floor round the domes, the inner wall at the north-east bend too."),
 c("F005","fixed","Both ends go on in context and fade: the north one towards x 1785, the south one between x 1540 and 1616, as on the game map."),
 c("F006","fixed","The wall is an arc on the library's circle; one even line is left."),
 c("F007","open","Unchanged: the shop's portico is still a step lighter than the ramp, the ramp's steps still have slanted and notched edges, and the aqueducts still have the plain tone of the street at 0."),
]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r1 of Eastern Adoulin, 257/0

Six of the seven findings of r0 are fixed. F007 (tones, for compose) is open. Two are new: one medium for the cartographer, one low for compose.

## Corrected from r0

In r0 the line at x 1158 beside the terrace was called right. That holds only from about y 1048 south. North of it the drop is under 1 yalm and people walk over it, so the line is too long.

## Checked and left as it is

- `reach` still lists three islands: the aqueducts' solid edges lie over the street as a bridge's do, and the part past the gate at x 1445 is closed in the game.
- `lint`: the gap at (710,906) is the waterway's mouth. The free ends are the two shore lines, the ramp's divider and the lines beside its stairs.
- `drops` beside walked floor: lamps, planters, carts and furniture, as before.
- `leaders`: cafe, library and auction house have no room in the data, and the leaders follow the game map's own.
- N-13 holds only the game map's compass.

## Unsure

- The castle road follows the data, longer than the game map's shortened form. Its stretch at y 620 to 668 has no paving in the data, only parapets.
- Whether bridges nobody reaches should take the tone of their height is not settled in the style guide.
""")
