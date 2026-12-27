import json,re
p='out/drawing.svg'; s=open(p).read()
a="L1025,617 L1027,600 L1014,588 L1009,592 L1009,598 L1003,610 L1014,624"
b="L1025,617 L1030,608 L1031,602 L1027,594 L1022,591 L1019,584 L1013,582 L1007,585 L1005,591 L1006,601 L1003,610 L1014,624"
assert s.count(a)==2; s=s.replace(a,b)
pool=" M1008,590 L1008,592 L1010,594 L1013,595 L1016,594 L1018,592 L1018,590 L1016,587 L1013,586 L1010,587 Z"
s,n=re.subn(r'(<path id="floor-2" [^>]* d="[^"]*)"',lambda m:m[1]+pool+'"',s); assert n==1
assert s.count(' data-pit="1"')==1; s=s.replace(' data-pit="1"','')
open(p,'w').write(s)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='shaft': e['text']="The shaft holds water (F005): mg view from inside shows a level waterline at about -43, over a bed at -50. wall-92 is its shore, closed, with no floor inside and no pit mark. The tunnel ends on a drop of about 13 yalms to the water, so the line runs on across its mouth. The game map fills it with green."
    if e['id']=='small-pool': e['text']="The north shaft ends in a small ice cave with a pool, a landmark of the game map (F001). The pool is cut out of the floor from (1008,586) to (1018,595), its edge has no line, and the cave wall runs round it with a narrow strip of floor between."
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([
{"id":"F001","reply":"fixed","text":"The cave's end wall now runs round the outside of the pool, about 3 px clear of it, and takes in the cave floor out to (1031,602). The pool is cut out of the floor, from (1008,586) to (1018,595), for the decorator to fill.","changed":["wall-2","floor-2"]},
{"id":"F005","reply":"fixed","text":"The view from inside shows the level waterline, as you say. The pit mark is off wall-92; its line stays closed as the shore, with no floor inside, and still closes the end of the tunnel.","changed":["wall-92"]}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace("- Whether the shaft should be a pit or have the game map's green.\n","")
r=r.replace("# Woh Gates, map 273/1, r0\n","""# Woh Gates, map 273/1

## r1

- **F001, fixed**: the wall of the small ice cave at the end of the north shaft runs round the pool, and the pool is cut out of the floor.
- **F005, fixed**: the shaft in the south-east holds water. It is no longer marked as a pit; its line is the shore.
- Nothing else changed. The brief only adds the handoffs of r0.

## r0
""").replace("## Unsure","### Unsure")
open('out/report.md','w').write(r)
