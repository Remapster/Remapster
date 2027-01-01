import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The terrace beyond the great hall now has a pale outer wall, as Akaden decided; the ledge, the hall's walls and the floor are unchanged and no arrow came back. Every hall, doorway and corridor can be followed. One low finding for compose: a tiny dark stub at each foot of the pale wall."
d['remarks']={"cartographer:ticket-2026-12-31":"followed"}
d['new']=[{"role":"compose","cell":"H-7/a4","box":[969,928,973,933],"ids":["wall-t9f1eb"],"severity":"low","category":"design",
"title":"Dark stubs at the two feet of the pale terrace wall",
"text":"Where the pale wall-t9f1eb meets the ledge at (971, 932) and (1077, 932), its last 2 px or so above the ledge line are in full ink, from about y 929 to the ledge. Seen at full size they are two dark dots on the ledge. drawing.svg has the whole wall pale in one piece, so the stubs are not in the drawing; the cartographer's handoff terrace-foot-stubs puts them down to the corner patch of compose. Right is a wall that stays at half strength down to the edge of the ledge line (F-03), with the join still closed (W-04). Both feet are in H-7; other maps with such a pale terrace may have the same."}]
d['changes']=[]
json.dump(d,open(p,'w'),indent=1)
