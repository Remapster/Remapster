import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The western exits can no longer be mixed up, the reef arrow starts at its way's end, the islets are pale and the ruin has its missing walls. Two blemishes stay: the tip of one mountain's foot touches the coast, and the ends of the ruin's short walls are drawn in two ways. No new faults."
d["remarks"]={}; d["new"]=[]
c=lambda i,s,w:dict(id=i,status=s,why=w)
d["changes"]=[
c("F001","fixed","The z27i arrow runs from the end of its way to a tip near 401,1172, above its own name. The way to Hazhalm Testing Grounds has only its own arrow at its end, and the two arrows read as separate."),
c("F002","fixed","The arrow starts at 1074,750, beside the open end of the way, and points up to the name. The 14 px gap the label check names is the faded end, so it is fine."),
c("F003","open","The hill in F-8 is clear, and the mountain no longer runs into the sea. But the tip of the mountain's right foot still lies on wall-47, at about 1440,885, at zoom 10. There is some 5 px between its left foot and wall-12, so a move alone hardly helps: make this mountain 5 to 10 % smaller, as L-06 allows in a group, and keep its place."),
c("F004","fixed","All seven islets have lines at half opacity and look like the islets beside them; the larger islands keep the full line."),
c("F005","fixed","wall-76 and wall-77 stand where the texture shows the two walls, and the ways past them are open."),
c("F006","open","Still so, and compose has to change it. Now wall-19 at 688,1216 and the new wall-77 at 688,1232 end in a point; wall-22 at 634,1223 and all other open ends of the ruin are square."),
]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r1 of 79/1, Caedarva Mire

Four of the six findings are fixed, the medium one among them. Two low ones stay open: F003 (the tip of a mountain's foot on the coast line, decorator) and F006 (ends of the ruin's short walls, compose). Nothing new was found.

## Unsure

- **Hilltops.** The data counts the hills as floor and their slopes as walkable; the map leaves them out, as the game map does. I agree with it, but no picture here proves that players cannot get up. Someone who knows the zone should confirm it.
- **Walls on level ground.** In places, such as west of wall-7 in H-9 and in the pocket at 1200-1240, 1256-1318, only rows of trees close the ground off. I judged these by the trees and the game map, not by a barrier in the data.
- **Way west of the camp.** It ends with the data at 1328,1184 without a zone line and fades out with no name; where it leads is not known from the files.
- **Coast.** It is traced by eye. Under the printed name of the Arrapago Islands it is a guess.
- **Islet lines.** Which small islands count as islets (S-02) and which as coast (S-04) is my choice; the style guide gives no size.
- **Drops.** The check lists 6104 drops with no line. I did not go through them all; I judged the banks by the pictures of the cells.
""")
