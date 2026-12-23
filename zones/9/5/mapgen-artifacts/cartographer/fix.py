import json
p='scratch/draw.py'; s=open(p).read()
def r(a,b):
    global s
    assert a in s,a
    s=s.replace(a,b)
r("L1005,966 L1007,970 A57","L1005,970 A57")
r("L1005,851 L1005,966 L1007,970\"","L1005,851 L1005,970\"")
r("M1007,970 A57,57 0 1 1 984,983","M1005,970 A57,57 0 0 1 1081,1024 A57,57 0 0 1 1024,1081 A57,57 0 0 1 967,1024 A57,57 0 0 1 984,983")
r("0 0 1 1007,970","0 0 1 1005,970")
r('"M1032,968 L1032,1005"','"M1032,969 L1032,1005"')
r("M1016,1005 A21,21 0 1 0 1032,1005","M1016,1005 A21,21 0 0 0 1003,1024 A21,21 0 0 0 1024,1045 A21,21 0 0 0 1045,1024 A21,21 0 0 0 1032,1005")
r("A21,21 0 1 1 1016,1005","A21,21 0 0 1 1045,1024 A21,21 0 0 1 1024,1045 A21,21 0 0 1 1003,1024 A21,21 0 0 1 1016,1005")
r("M1012,1017 A14,14 0 1 0 1036,1017","M1012,1017 A14,14 0 0 0 1024,1038 A14,14 0 0 0 1036,1017")
open(p,'w').write(s)
h=[
("lift-hall-shaft",["decorator","reviewer"],"The game's map fills the round hall as one plain floor. Here only the landing, the bridge, the ring and the lift disc are floor; the rest of the circle is an open shaft, left without floor like the pits. Their edges are drops.",[964,964,1084,1084]),
("lift-disc",["decorator","reviewer"],"The disc inside the ring is the lift (its floor is not in the pictures). The line round it is the drop when the lift is away; it is open to the north at gate _i9g, where people board.",[1008,1008,1040,1040]),
("open-pits",["decorator","reviewer"],"The outlined areas without floor beside the three galleries are pits open to the storey below, darker on the game's map. The outer line is the far wall, the inner line the parapet of the walkway. Marker map_j lies in the east pit; no floor is drawn under it.",[1095,966,1133,1083]),
("open-pit-south",["decorator","reviewer"],"Open pit, as open-pits.",[966,1095,1083,1146]),
("open-pit-west",["decorator","reviewer"],"Open pit, as open-pits; people walk round it on the west side.",[853,1030,890,1083]),
("drop-hole",["decorator","reviewer"],"The small square is a real hole where people drop to the storey below (marker drop_k). The game's map does not draw it. The floor fill runs on under it so that the marker stands on floor.",[985,1177,999,1191]),
("stair-stand-west",["decorator","reviewer"],"The lines are the sides of a stair and of a stand about 2 yalm high, with a tall device against the north wall. People go up from the south, where the lines are open. The game's map leaves it out.",[849,963,879,994]),
("stair-stand-east",["decorator","reviewer"],"As stair-stand-west: a stand with a low drum-shaped device against the east wall, the stair open to the west.",[1181,977,1213,1007]),
("corridor-cut",["decorator","reviewer"],"The corridor goes on west into map 9/6 at the foot of a stair, so its end is open and fades. It is the only way the game's map shows as leaving; the brief's other ways to 9/6 and 9/7 are seams inside drawn floor, or wall tops.",[866,848,900,880]),
("one-line-walls",["reviewer"],"Walls about 1 yalm thick at the doors, and the parapets, are one line each, so some lines lie 1 to 3 px off the edge of the data's floor. The half pillars along the corridors are left out, as on the game's map.",[838,851,1210,1210]),
]
json.dump([dict(id=a,**{"for":b},text=c,applies_to={"box":d}) for a,b,c,d in h],open('out/handoff.json','w'),indent=1)
