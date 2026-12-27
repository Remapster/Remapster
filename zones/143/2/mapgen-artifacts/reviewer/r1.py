import json
d={"format":"remapster-review-delta/1",
"summary":"The tunnel in J-6 now ends on both sides of the heap of boulders, as on the game map, and nothing else on the map moved. What is left are two low seams in the floor's tone, both for compose. The map is ready from the roles' side.",
"remarks":{},
"coverage":{
"I-6":"unchanged and clean; the tone patch of F003 only touches its south edge",
"J-6":"both arms close with a rounded end on the old walls, no gap and no floor between; the rest of the loop is unchanged",
"I-7":"unchanged; the two seams of F002 and F003 still show",
"J-7":"wall-26 runs exactly as wall-5 did; the narrow spot at d1 stays open, and the handoff's steps of about 1 yalm fit what I measured"},
"new":[],
"changes":[
{"id":"F001","status":"fixed","why":"wall-27 closes the north arm and wall-28 the south arm; both meet the side walls, and floor-1 has no floor between them"},
{"id":"F002","status":"open","why":"the tone still stops in a straight line at y 896, where the strip begins"},
{"id":"F003","status":"open","why":"the upright edge at x 1101 with its cut corner is still there, and so is the small corner on the east side"}]}
json.dump(d,open('out/review-delta.json','w'),indent=1)
d["coverage"]["H-6"]="unchanged: hall, heap and both alcove ledges as before"
json.dump(d,open('out/review-delta.json','w'),indent=1)
d["coverage"].update({"H-7":"unchanged and clean, all ways open","H-8":"unchanged and clean","I-8":"unchanged: west chamber clean, the channel's two sides taper at y 970"})
json.dump(d,open('out/review-delta.json','w'),indent=1)
d["coverage"]["J-8"]="unchanged and clean"
json.dump(d,open('out/review-delta.json','w'),indent=1)
r=open('out/report.md').read()
i=r.index("- **Narrow spot in J-7"); 
r="""# Review r1, map 143/2 (Palborough Mines)

F001 is fixed: the tunnel in J-6 ends on both sides of the heap of boulders. F002 and F003 (both low, for compose) are still open. Nothing new.

What I am unsure of:

- **Heap of boulders in J-6 (1246,776).** It is closed now, as on the game map. The easiest way over it had steps of 1.2 to 1.3 yalm, only just above the climb of 1.0 in the brief. Somebody who can walk there in the game would settle it.
"""+r[i:]
open('out/report.md','w').write(r)
