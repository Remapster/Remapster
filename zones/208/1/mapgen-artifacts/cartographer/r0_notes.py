import json
p='out/handoff.json'
h=json.load(open(p))
i=next(k for k,e in enumerate(h) if e['id']=='broken-floor-way-down')
h[i:i+1]=[
 {"id":"great-hall-one-way-drop","for":["decorator","reviewer"],"meant":True,
  "text":"By the remark hall-south-edges-whole the south edge of the great hall is one ledge without a gap. People can drop from the hall to the sand, about 5 to 7 yalm down, and not get back up: a one-way drop (E-09), from north to south. The open sand between the slabs, south of about (1206, 877), is where the tester went down. So the exit z5s0 in the north-east cannot be reached on foot from the rest of the map; that is meant.",
  "applies_to":{"box":[1139,845,1296,912]}},
 {"id":"exit-z5s0-one-way","for":["reviewer"],"meant":True,
  "text":"Exit z5s0 to Eastern Altepa Desert is walled off from the other exits on purpose: the only way between them is the one-way drop at the south end of the great hall.",
  "applies_to":{"feature":"z5s0"}},
 {"id":"square-hall-one-way-drop","for":["decorator","reviewer"],"meant":True,
  "text":"As in the great hall, by the same remark: the south edge of the square hall is one ledge without a gap, and a one-way drop (E-09) from north to south, down to the tunnel to Cloister of Tremors and the passage to 208/2. The open sand lies south of about (694, 1261).",
  "applies_to":{"box":[627,1230,785,1296]}},
]
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
p='out/report.md'
s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
a=s.index('# Quick'); b=s.index('## Moved or left')
s='''# Quicksand Caves, map 208/1, round r0 of the regeneration

## This round

- hall-south-edges-whole, done: the south edge of the great hall (ledge-1) and of the square hall (ledge-4) runs on by the points in the remark to the start of ledge-t33952 and ledge-tdee9b. Neither has a gap now. The edges of the floors on both sides (floor-6, floor-11, floor-12, floor-17) follow the new lines. The slabs below keep their ledges, and the sand between them is open floor.
- Both edges are now one-way drops from the hall to the sand. The handoff tells the decorator, for the arrows.
- The exit in the north-east (z5s0) can therefore not be reached on foot from the rest of the map. That follows from the remark and is meant.
- Nothing else in the drawing changed.

## The map

The whole map is drawn: the halls and corridors with built walls, the tunnels, the cave and the chambers with natural ones.

'''+s[b:]
r("The edges of the slabs are ledges, open in the middle where the slabs tilt down to the sand.","The edges of the halls and of the slabs below are ledges, without a gap.")
i=s.index('- The way down over'); j=s.index('- The floor past the passage')
s=s[:i]+s[j:]
s=s.rstrip()+"\n- The drop check still lists six short drops with no line, 1.1 to 4.1 yalm: small boulders and things standing in the great cave and the southern chambers. They are left out as before.\n"
open(p,'w').write(s)
