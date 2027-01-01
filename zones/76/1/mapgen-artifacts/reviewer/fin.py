import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="All 42 doorways are now 8 px wide, 4 px to each side of their middle, also those between two chambers side by side; the wall ends and the floor meet them without a gap, and all 11 doors are open. The rest is as it was approved: all floor hangs together, the twelve flights and the teleporter platform are in place. One blemish for compose: the free ends of the three screen crosses are cut off square."
d["remarks"]={"cartographer:ticket-2026-12-31":"followed"}
d["new"]=[{"role":"compose","cell":"H-10/c3","box":[1010,1266,1038,1294],
"ids":["wall-88","wall-89","wall-90","wall-91","wall-92","wall-93"],"severity":"low","category":"design",
"title":"The free ends of the screen crosses are cut off square",
"text":"The three screen crosses, centred on (1024, 1280), (832, 1216) and (1216, 1216), end in the open on all four arms, 12 ends in all, and map.svg draws each at its full 3 px with a square end. W-10 has a built wall under 112 px narrow to half its width over its last quarter, here 6 px, and never end square. drawing.svg has the plain lines W-10 asks for, so the cartographer has nothing to change; compose leaves out the taper, perhaps because the two lines of a cross meet in their middle. Place and length of the crosses are right. Also in: F-9, G-9, F-10, G-10, I-9, J-9, I-10, J-10."}]
d["changes"]=[]
json.dump(d,open(p,'w'),indent=1)
