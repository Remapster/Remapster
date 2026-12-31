p="scratch/build.py"; s=open(p).read()
s=s.replace("(1347, 833), (1347, 929)]","(1347, 833), (1347, 935)]")
s=s.replace("d_2 = [(1341, 935), (1270, 935)]","d_2 = [(1347, 935), (1270, 935)]")
s=s.replace("open_d = d_1 + rock_s[1:] + d_2[1:]","open_d = d_1[:-1] + rock_s + d_2[1:]")
s=s.replace("(1262, 1003), (1284, 1002), (1289, 968), (1281, 945)","(1258, 1002), (1277, 1003), (1286, 997), (1289, 968), (1281, 945)")
open(p,"w").write(s)
import json
B=lambda *b:{"box":list(b)}
D,R,E="decorator","reviewer","editor"
h=[
("one-line",[D,R],"One wall line stands for each parapet, on its inner face where people are stopped. The ragged outer rim of the stone, 8 to 10 px further out, is left out on purpose, and so are its traced lines.",B(590,560,1470,1360),1),
("island",[R],"The whole map is one island with no exit: people arrive and leave by the Veridical Conflux at 722,1066. A closed rim is right here (T-06).",B(590,560,1470,1360),1),
("broken-ends",[D,R],"Five walkways break off in the air and lead nowhere. Each ends in a jagged wall line, with no opening, no arrow and no exit label. The ends are at 976,604; 1360,576; 602,1076; 1115,1332 and 1450,1332.",B(590,560,1470,1360),0),
("stairs",[D],"Stairs on the five broken ends, left as plain floor. Boxes in px: north 963,599 to 989,616, going down to the north; north-east 1347,574 to 1373,622, up to the north; west 602,1063 to 650,1089, up to the west; south 1114,1319 to 1163,1345, up to the west; south-east about 1428,1319 to 1456,1345, down to the east.",B(590,560,1470,1360),0),
("openings",[E,D,R],"The openings between the walkways have an outline, no fill and no pit mark (W-12). The 3D view shows nothing in them, only its empty background. What does one see there in the game: sky, or black? If black, they would be pits.",B(733,705,1347,1319),0),
("obelisks",[D,R],"The four small squares at 784,756; 1296,756; 784,1268 and 1296,1268 are tall obelisks with a gold band that people walk round. No holes.",B(779,751,1301,1273),0),
("rocks",[D,R],"Two rocks stand on the eastern platform: a large one at 1334,1024 and a small one at 1348,943 against the corner of the parapet. Both are outlined with bare paper inside. The floor data runs on under them, so that they stop people is judged from the 3D view.",B(1318,925,1360,1042),0),
("earth",[D,R],"At three places the parapet is gone and the paving gives way to earth with a tree and shrubs: there the edge is a natural line and the floor is natural ground. The three smaller patches of earth inside the paving, at 749,781; 1038,1243 and 1364,995, are left as paving, as natural ground there would look like a hole.",B(700,670,1380,1350),0),
("claws",[D],"Twelve claw-shaped rocks stand on the parapets of two walkways, three on each side: at x 880, 912 and 944 on y 804 and 836, and at x 1136, 1168 and 1200 on y 1188 and 1220. They lean over the way like ribs. Not drawn; they could be landmarks.",B(870,780,1212,1244),0),
("wall-h9",[D,R],"The tall ruined wall at H-9, with pillars and a gold pattern, stands on the parapet line and is drawn as that same line.",B(984,1080,1100,1096),0),
]
json.dump([dict({"id":i,"for":f,"text":t,"applies_to":a},**({"meant":True} if m else {})) for i,f,t,a,m in h],open("out/handoff.json","w"),indent=1)
open("out/report.md","w").write("""# Walk of Echoes, 182/114, round r0

There is no feedback and there are no findings. There is no game map either, so every shape comes from the texture map, the height map and the 3D view.

## What I drew

- One floor on level 0: the stone platforms and the walkways that join them. The rim is closed, as the map has no exit.
- One wall line for each parapet, on its inner face. The ragged outer rim of the stone is left out.
- A wall line across the five walkways that break off in the air.
- A natural edge and natural ground at the three places where the parapet is gone and earth shows. The unseen walls in the data run there too.
- Four obelisks and two rocks, each with bare paper inside.

## Left out on purpose

- Three smaller patches of earth inside the paving. They are level with it.
- Shrubs, and twelve claw-shaped rocks on the parapets of two walkways. The drops that `svgq.py finish` still lists are these.
- The strip of stone outside the parapets. The brief lists it as floor nobody walks; it is 8 to 10 px wide and would double every line.

## Unsure

- What one sees in the openings between the walkways: sky or black. They have no fill until an editor says.
- Whether the two rocks in the east stop people. The floor data runs on under them.
- Whether natural ground at the three broken edges reads well, as its colour is close to the bare paper.
""")
