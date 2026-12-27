import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']=("Both streams show now, cut cleanly out of the floor and running under the plank bridges, and the four houses stand the right way round. "
"The streams still have the colour of a river where 65/1 has that of a pond. The one-way arrow waits for the editors.")
d['new']=[{"role":"cartographer","cell":"G-7/c3","box":[883,910,909,920],"ids":["wall-36","wall-37","wall-53","wall-54"],"severity":"low","category":"design",
"title":"The old front walls double the new fronts of the four houses",
"text":"Each house has its own outline now, with the front to the court. The short walls wall-36, wall-37, wall-53 and wall-54 lie about 1 px beside those fronts, so each front looks up to twice as thick as the rest of the outline and has uneven steps, clearest at house-north from 886,914 to 904,919. Right: these four walls go, as the decorator asks in the handoff house-fronts-doubled. The court walls wall-21, wall-11, wall-13 and wall-15 and the floor stay as they are; the houses' paper fill covers what lies behind. Also in: G-8, H-8, I-9."}]
C=[("F001","open","Nothing changed: the arrow has the same size, its head lies in the narrow tunnel, and its border pales wall-57, wall-17, wall-18 and wall-25. It waits for the editors."),
("F006","open","Both streams show on the finished map, with a thin edge, along the banks in the texture and under the plank bridges. One point of the zone review is left: water.stream-west and water.stream-east still have the class rm-f-water, and 65/1 has rm-f-pond. Both beds are closed at each end, so they are standing water. Right: rm-f-pond as the fill of both; the shapes and the edge class stay."),
("F008","fixed","All four houses have the round side in the hill and the shallow front to the court, with a paler ring of radius 6 in the middle, as the zone review describes. The court wall reaches each on both sides. The doubled fronts are a new finding for the cartographer."),
("F010","fixed","floor-1 has a hole for each stream, and it matches the drawn water: no paper and no strip of floor shows at the banks. floor-2 and floor-3 are whole. This is not the point of F007, which is about the jar huts; only the boxes overlap. I was wrong that the west court stays in one piece: the ground south-east of the stream is closed off in the drawing. The heights bear that out, as wall-31 is a bank about 2 yalm high, so nothing is to change."),
("F011","fixed","The same fault as F010, and put right by the same cut: both streams show, and the plank bridges stay whole over the east one.")]
d['changes']=[dict(id=a,status=b,why=c) for a,b,c in C]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
