import json
p='out/handoff.json'
h=json.load(open(p))
h=[e for e in h if e['id']!='closed-gates']
R=["cartographer","decorator","reviewer"]
S=" By E-11 the map ends at this line with a closed wall: leave out all floor and pale walls behind it, and whatever stands there. The trim land still shows that ground, and the game map draws it; neither is a reason to draw it. The box is the land to leave out, not a line to cut along."
def add(i,b,t): h.append({"id":i,"for":R,"applies_to":{"box":b},"text":t})
add("closed-e7",[140,184,157,211.4],"E-7: a palisade (saku_00, saku_01) spans the way from (142.8, 211.3) to (146.4, 211.2), without a gap. Reached floor stops at it, y about 211.4."+S+" A beastmen's hut stands behind it at (144, 202). The short pieces of palisade south of the line, y 212 to 216, stand on reached floor and people walk round them.")
add("closed-e11",[133,363,164,392],"E-11: a shut stone gate (ts_gate00) spans the way. Reached floor stops at its north side, from about (142, 362.8) to (148.8, 363.1)."+S+" That is the whole way on to the former exit at E-12.")
add("closed-h11",[241,333,252,360],"H-11: a shut stone gate (ts_gate00) spans the way. Reached floor stops at its west side, x about 241, from y 334 to 338."+S)
for e in h:
    if e['id']=='gorge-unreached':
        e['for']=R
        e['text']=("No path reaches the foot of the gorge in this zone: both banks, the low bridge, the cave behind the waterfall and the side tunnels at the west end. Its former exit at C-8 is gone. "
        "Whether E-11 takes it out is not certain. No gate, wall or palisade stands between it and the reached land: it lies open below the cliffs people walk along, and the game map draws the creek. So I read it as F-03, drawn with paler lines (data-unreached), as it is now, and the trim gorge stays. "
        "If the reviewer or the editors read the lost exit as a closing, the banks, tunnels and cave go, and the creek stays. The timber bridge at (180, 244), on the land above, is reached and shows in the trim land.")
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
