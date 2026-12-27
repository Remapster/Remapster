import json
p='scratch/draw1.py';t=open(p).read()
for a,b in (("1024,1142 1031,1134 1033,1108 1035,1094","1024,1142 1031,1136 1040,1132 1039,1112 1035,1094"),("1036,1145 1040,1134 1039,1112 1035,1094","1036,1145 1040,1132")):
    assert t.count(a)==1,a; t=t.replace(a,b)
open(p,'w').write(t)
h=[x for x in json.load(open('out/handoff.json')) if x["id"] in("jungle-way","door-5p4","game-map-shift")]
R=["decorator","reviewer"]
h+=[
{"id":"wall-and-ledge","for":R,"text":"Each chamber has two lines where its shelf is wide enough to show: the wall behind the shelf and a ledge (ledge-1 to ledge-16) at the drop of about 3.5 yalms. The game map draws one line only, near the drop. This replaces the earlier note wall-foot, which left the shelves out as rock.","applies_to":{"box":[765,825,1295,1230]}},
{"id":"ledge-ends","for":R,"text":"Ten ledges end free on purpose: there the slope eases to 50 degrees or less, the limit of the walkable data, and people can get onto the shelf.","applies_to":{"box":[765,825,1295,1230]}},
{"id":"corner-pits","for":R,"text":"The two hollows in the tunnel corners are pits now, wall-6 and wall-7, with their floor taken out. The narrow strip of rock slope behind each is left out, so the pit's line is the cave wall there. The gold shapes hollow-southwest and hollow-east with their edges have to go (F003).","applies_to":{"box":[874,1188,1430,1243]}},
{"id":"chamber-hollows","for":R,"text":"The hollows inside the chambers (2 to 3 yalms deep) and the small ones in the tunnels stay without line and mark: the walkable data runs over them, the game map draws none and no finding asks for them. If the other maps draw those as pits too, they should be the same here.","applies_to":{"box":[765,825,1345,1225]}},
]
for i,b in {"west-chamber-west":[767,857,784,933],"west-chamber-south":[799,1069,887,1104],"middle-chamber-west":[1017,1130,1043,1203],"middle-chamber-north":[1171,1075,1268,1107],"east-chamber-south":[1189,941,1267,975],"east-chamber-west":[1152,867,1169,931]}.items():
    h.append({"id":"shelf-"+i,"for":R,"meant":True,"text":"A shelf nobody can walk up to: its slope is over 50 degrees all along. It is drawn with its ledge closed, as F004 asks, and is no mistake.","applies_to":{"box":b}})
json.dump(h,open('out/handoff.json','w'),indent=1)
L=[f"ledge-{k}" for k in range(1,17)]
json.dump([
{"id":"F002","reply":"fixed","text":"Both are pits now: wall-6 in the southwest corner and wall-7 in the east one, each one closed wall line with data-pit=\"1\", its floor taken out. The outer side of each pit is the cave wall there, as only a narrow strip of rock slope lies behind. The way round the corner stays open, about 19 px wide in the southwest and 14 px in the east at its narrowest.","changed":["wall-6","wall-7","wall-tafd02","wall-4","wall-ted7c7","wall-5","floor-1"]},
{"id":"F004","reply":"fixed","text":"Ledges drawn at the drop round all three chambers, ledge-1 to ledge-16, and the walls moved out to the back of the shelf. One correction: the drawing did have a line at the drop, the cave wall itself (wall-tf5251 at your spot 780,900), and the shelf was left out as rock, not drawn as one floor with the chamber. That was wrong too: measured at 50 degrees, the limit of the walkable data, ten of the sixteen shelves can be walked onto from the chamber. Their ledges end free there. The other six are closed and marked as meant in the handoff. Where the rock comes down steeply without a shelf there is only the wall. I cannot see map 5's drawing here, so please compare the two.","changed":L+["wall-tac94b","wall-tf5251","wall-tafd02","wall-tcf536","wall-t05b1e","wall-t38044","wall-t7a6c1","wall-t730ce","wall-t27fc4","wall-tf8f2b","wall-te2a34","wall-tfa61f","wall-te2891","wall-t11b91","wall-tb6c36","wall-ta60bf","wall-tdbd1f","wall-ted7c7","floor-1"]},
],open('out/replies.json','w'),indent=1)
open('out/report.md','w').write('''# Report, map 205/4, r1

## Findings
- **F002, fixed.** The two hollows in the tunnel corners are pits (wall-6, wall-7), their floor is taken out, and the way round each stays open.
- **F004, fixed.** The chamber walls moved out to the back of the shelf and sixteen ledges stand at the drop. In r0 the wall stood at the drop and the shelf was left out as rock. Ten shelves can be walked onto at 50 degrees, the limit of the walkable data; their ledges end free there. Six cannot, and their ledges are closed.

## Left as it was
- The tunnels, the passages and the exit to Yhoator Jungle, but for the walls that meet the pits.
- The hollows inside the chambers and the small ones in the tunnels: no line, as the walkable data runs over them and the game map draws none.

## Unsure of
- Whether the chamber hollows should be pits like the two in the corners. They are 2 to 3 yalms deep. This depends on how the other maps of the zone draw them.
- Which shelves can be reached. At 45 degrees none of those measured could be; at 50 degrees ten can.
- The match with map 5: its drawing is not in this folder.
- How the ways past the passages bend: taken from the game map, not measured on the next map.
''')
