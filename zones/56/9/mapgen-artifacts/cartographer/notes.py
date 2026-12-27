import json
D=["decorator","reviewer"]
H=[
("pools",D,"The pools are cut out of the floor and their rims are drawn already, as thin water edges at about half the height of the bank. Fill them with water up to these lines and add no second edge. The parts under the two rope bridges have no line, as the banks are left out under a narrow bridge.",{"box":[805,870,1245,1180]}),
("rope-bridges",D,"Two rope bridges at 13 over ground at 2 to 5: plain bars on floor-L1. The trap doors in their middle are plain floor.",{"box":[825,1060,924,1160]}),
("high-banks",D,"The heavy lines inside the two halls are the edges of banks at about 15 over ground at 4 to 8, taken from the height map as the tracer has only bits of them. People can drop off them, and there is no way back up at these edges.",{"box":[772,836,1280,1216]}),
("ramps",D,"In six chambers the way winds down round a rock. The line that ends in the open there is the drop between the high side and the ramp; it fades where the slope can be walked. The game map leaves it out.",{"box":[765,895,1350,1275]}),
("standing-rocks",D,"The five closed outlines in the halls are standing rocks, each about 10 yalms wide. They are not holes. The game map does not draw them.",{"box":[800,860,1245,1176]}),
("storehouse-decks",D,"Two wooden decks at 19 with floor at 15 under them. The stairs lie between the two south lines of each: x 717 to 728 and x 744 to 755, y 1056 to 1064. The decorator can draw the steps there.",{"box":[708,1028,764,1068]}),
("hall-size",["reviewer"],"The game map draws the rims of both halls up to 12 px further out than the data. The drawing follows the data; a few thin spikes of the rim are left out.",{"box":[765,836,1285,1216]}),
]
out=[{"id":i,"for":f,"text":t,"applies_to":a} for i,f,t,a in H]
for i,b,t in (("low-ground-north",[1160,840,1272,930],"Low ground of the north-east hall, north half: reached by dropping off the high banks. The pool lies between it and the south half."),
 ("low-ground-south",[1160,926,1272,1014],"Low ground of the north-east hall, south half: reached by dropping off the high banks."),
 ("low-ground-west",[778,1125,860,1204],"South-west corner of the west hall: reached by dropping off the high banks, or through the pool if it can be waded.")):
    out.append({"id":i,"for":D,"text":t,"meant":True,"applies_to":{"box":b}})
json.dump(out,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Periqia, map 56/9, round r0

There were no remarks and no findings.

## What is drawn
- The caves as one natural floor, with their outline from the walkable floor. The ways to 56/7 (two) and 56/10 are open and run on 36 px.
- The high banks of both halls, from the height map at 12.5 yalms.
- The two rope bridges and the two storehouse decks, on the upper level.
- The rock pillars of the tunnel junctions, and five standing rocks in the halls.
- The drop beside the ramp in six chambers.

## Left out or moved on purpose
- Thin spikes and small nooks of the rims, crates, wrecks in the pools, gate bars and gate frames. The ways through the gates are open.
- The traced lines round the rocks in the ramp chambers, except on the side of the drop.
- The pool banks under the rope bridges.
- The rims follow the data where the game map draws the halls larger.

## Unsure
- Whether the pools can be waded. If not, three pieces of low ground can only be reached by dropping off the banks; the reach report names them, and the handoff marks them as meant.
- The pool rims drop 2 to 4 yalms, some of it steep. They are drawn as thin water edges, not as ledges, so that the banks stand out.
- The game map leaves out the ramp drops and the five standing rocks. They are drawn because they change the way people walk.
- Whether the drops off the banks should have red arrows; that is for the decorator and the reviewer.
""")
