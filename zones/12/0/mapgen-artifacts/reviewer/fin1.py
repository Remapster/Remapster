import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage']['D-12']="unchanged: foot of the pale outline wall-108"
d['summary']="The five findings for the roles are put right: the drop on the north walk has its ledge, two arrows start on the floor, and the jogs, doubled lines and crooked arm are gone. Nothing new came up. Only the question for the editors about the length and the light border of the one-way arrow stays open."
d['new']=[]
C=lambda i,s,w:dict(id=i,status=s,why=w)
d['changes']=[
C("F001","fixed","ledge-7 runs from wall to wall at y 959, (1210,959) to (1222,959), where the height map steps; ledge-1 is unchanged."),
C("F002","fixed","The tail of one-way-mine-shaft now lies on the plank way at about (1266,859) and that of one-way-deck-ledge on the deck at about (885,1072); both still cross their ledge and their heads lie on the lower way."),
C("F003","open","Unchanged. The tails of one-way-north-walk, about (1229,1005), and one-way-deck, about (864,1140), still lie off the floor, since the stencil is longer than these decks. The light border still fades the walls and ledges beside every arrow, the new ledge-7 too. The other three arrows now start on the floor. For the editors."),
C("F004","fixed","wall-32 and wall-33 meet at (765,743), wall-23 and wall-22 at (1390,1114); both bends are smooth and the floor runs to the line."),
C("F005","fixed","One line of normal width on each side of both ramps, at y 1382 and y 1114; the platforms' outlines end on it and the ramps are open."),
C("F006","fixed","The south arm is straight at x 1544 and 1557 with its wider part and a straight end at y 1171, as the height map has it."),
]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r1, Newton Movalpolos (12/0)

F001, F002, F004, F005 and F006 are fixed. No new findings.

Open, for the editors: F003. The one-way arrow is longer than two of the decks, so its tail lies off the floor there, and its light border fades the walls and ledges beside it. The roles cannot change either.

Unsure of:

- **Arrow at ledge-3, (884,1046).** The cartographer and the decorator both say it works one way. The data shows only the drop of about 3 yalms.
- **pillar-2 and pillar-8** are only on the game map; the data has no rock there. They stay, since the game map draws them.

Reach now names other exits as cut off than in r0 (z0c0, z0c2, z0c4, z0cc and z0ce). The new ledge-7 closes the way north for its count. The floor is in three parts joined only by one-way drops, as the cartographer's handoffs say, so this is right.
""")
