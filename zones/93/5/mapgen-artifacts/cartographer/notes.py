import json
from pathlib import Path
P=Path(__file__).resolve().parent.parent
A=["decorator","reviewer"]
def e(i,t,b,meant=False,f=A):
    d={"id":i,"for":f,"text":t,"applies_to":{"box":b}}
    if meant: d["meant"]=True
    return d
H=[
e("west-gates","Three gates (_kl7, _kl8, _kl9) in the foot of the wall under the west deck (floor 0) lead to maps 93/13 and 93/17. The deck (height 20) lies over the ways behind them, so its edge stays one solid line above the gates, and each way is shown by two dashed sides under the deck, as far as the tunnels of those maps run there. They have no context floor: compose lays that over the deck, which people walk on. svgq doors calls the three doors shut for this reason. Their links belong at the gates, on the hall side of the edge.",[904,938,942,1046]),
e("mound-1","Mound 5 yalm over the hall floor with banks too steep to climb: people can only drop from the deck onto it and from it into the hall. The game map does not show the mounds.",[938,930,978,949],True),
e("mound-2","As mound-1.",[938,959,984,988],True),
e("mound-3","As mound-1.",[938,996,984,1026],True),
e("mound-4","As mound-1.",[938,1035,979,1055],True),
e("terrace-tunnel","Covered way (floor 14) that joins the two lower east terraces under the upper one (height 20): two dashed sides. The solid lines across its mouths are the edges of the upper terrace, a drop of 6 yalm.",[1040,983,1051,1004],True),
e("south-east-bank","Steep earth bank between the south terrace and the hall floor. Nobody climbs it. The line on its north side is the terrace's edge as the game map draws it.",[1030,1036,1057,1051],True),
e("stairs-east","Four flights of log steps, all running north-south, plain floor in the drawing. From the hall: x 1010-1014, y 995-1007, up to the north, to the landing at 5; x 1015-1020, y 992-1008, up to the south, to the landing at 8; x 1022-1028, y 984-1000, up to the north, to the landing at 16; x 1029-1035, y 985-996, up to the south, to the upper terrace at 20. The lines beside them are the drops between the flights. The game map leaves the flights out.",[1004,972,1037,1016]),
e("landing-16","The landing at 16 lies 2 yalm over the north terrace, so there is a ledge between them; people can only drop down there.",[1020,972,1038,985]),
e("cave-pillar","Rock pillar from floor to ceiling, no hole. The game map does not show it.",[843,1133,856,1144]),
]
(P/'out/handoff.json').write_text(json.dumps(H,indent=1))
(P/'out/report.md').write_text("""# Ruhotz Silvermines, 93/5: cartographer, r0

First drawing. There were no remarks and no findings.

## Drawn
- Caves and tunnels: the traced lines, simplified, as natural walls. The ways to 93/0, 93/4, 93/6 and 93/14 are open and run on a short way.
- Great hall: west deck, bridge with its two abutments, hall floor, and four earth mounds the game map leaves out.
- East terraces: north, south and upper terrace, three landings, and the covered way under the upper terrace.

## Different from the game map, on purpose
- The mounds, the rock pillar in the south-west cave, the covered way and the edges between the flights of steps are added from the data.
- The edge of the west deck is straight, as its floor is planks; the game map draws it uneven.
- Between the hall and the south terrace the line follows the cliff, 6 to 8 px west of the plank edge the game map draws.
- The three gates under the west deck are shown by dashed sides below it, with the deck's edge solid above. They have no floor of their own past the gate, as it would cover the deck.
- The low humps in the south-west cave (about 1.4 yalm) have no line.

## Unsure
- Whether the three gates read clearly enough. `svgq.py doors` calls them shut, because the deck's edge runs above them.
- The steps in the east hall are only 6 to 8 px wide, so the lines beside them stand close together.
- That nobody can climb the mounds is judged from the height map (5 yalm up within about 3 yalm), not from the game.
""")
