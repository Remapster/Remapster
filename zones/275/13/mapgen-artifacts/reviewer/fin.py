import json
p='out/review-delta.json'; d=json.load(open(p,encoding='utf-8'))
d['summary']="The map is complete and clean: true shapes, joined walls, every part reachable. Both changes of the ticket are there: the lift shaft at J-6 to K-8 is a closed brown square with a line across the corridor's end, and the hall at I-9 has its two piers. No finding."
d['remarks']={"cartographer:wall-blocks-in-halls":"followed","cartographer:lift-shaft-pit":"followed","reviewer:lift-shaft-pit":"followed"}
d['coverage'].update({
"H-9":"the west pier has its tip at (1046, 1120), the floor follows it; the corridor from the chambers keeps its full width into the hall",
"I-9":"the east pier has its tip at (1186, 1120); doors _7m3 and _7mu and the south corridor stay open and as wide as before. The four short drops the check lists are lamp feet and need no line",
"H-10":"only the outer corner of the corridor, joined",
"I-10":"the south corridor is open at door _pmc and fades out past it"})
json.dump(d,open(p,'w',encoding='utf-8'),indent=1,ensure_ascii=False)
