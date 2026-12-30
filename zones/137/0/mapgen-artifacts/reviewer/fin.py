import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The map has what the ticket asks: the long crevices on the terraces are about 12 px wide, brown and with open floor between them. Both remarks are followed, three of the four open findings are fixed and one is accepted. One low blemish is new: a fourth snow drift, at G-8, has no line."
d['remarks']={"cartographer:far-cliffs-whole":"followed","cartographer:southeast-crevice":"followed"}
d['coverage']['G-8']="wall-95 ends on the dark wall as asked; camp walls and rock clear of the ways; a snow drift at c1 has no line"
d['new']=[{"role":"cartographer","cell":"G-8/c1","box":[902,970,923,983],"ids":["ledge-t589aa"],"severity":"low","category":"missing",
"title":"a fourth snow drift with steep sides has no line",
"text":"From (904, 972) by (912, 976) to (921, 981) the height map has a narrow drift of the same kind as those under ledge-t03a73, ledge-t589aa and ledge-1: about 25 yalm on top, 20 to 22 on both sides, so a step of about 3 yalms, and barriers.geojson has it as a face nobody crosses. The other three have a line (W-05), this one has none. Right: one short open ledge like ledge-t589aa along its top, from (904, 972) to (921, 981). ledge-t589aa is only the model and stays as it is. How to see it: ./xi crop 137 0 890,955 940,995 --zoom 14 --maps map,height,walkable."}]
d['changes']=[
{"id":"F001","status":"accepted","why":"ledge-1 stands on the drift I asked for. ledge-t589aa may stay: I measured a step of about 4 to 5 yalms along it, and W-05 says the walkable floor does not tell there."},
{"id":"F002","status":"fixed","why":"the spur is gone and wall-51 has a plain corner at (550, 950)"},
{"id":"F003","status":"fixed","why":"wall-94 is a brown pit on the points of wall-23; it goes to x 704 so that it is about 12 px wide (W-12)"},
{"id":"F004","status":"fixed","why":"wall-74 and wall-85 both taper to a point, clear of the tunnels"}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
