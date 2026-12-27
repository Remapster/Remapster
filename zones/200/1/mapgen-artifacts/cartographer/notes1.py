import json
h=json.load(open('out/handoff.json'))
for e in h:
    if e["id"]=="north-bend": e["text"]="The exit to Sauromugue Champaign is at the pillars, y 830. The bend to the west north of it is real floor and is drawn as the way past the exit (floor-2, context), fading out at (864, 768) where the data ends, as on 200/2 (F003). The game map leaves the bend out. The exit's arrow can start at the new end."
    if e["id"]=="broken-stairs": e["text"]="ledge-1 at y 941 is where the flight has collapsed: about 1.7 yalm down, from north to south. The game map does not show it. F002 asks the decorator for a red arrow here, as on 200/2. Still open: a rubble block about 1 yalm high at the west wall, (1051, 943), may let people climb back up; the pictures do not settle it."
h.append({"id":"wall-15-end","for":["reviewer"],"text":"wall-15 runs up to (998, 1075) and back down to (998, 1086) on purpose: with a free end there, compose pulls it onto the hole wall-52 and the wall slants.","applies_to":{"box":[992,1069,1004,1090]}})
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([
{"id":"F001","reply":"fixed","text":"The last corner is now (996, 1077), and the tail keeps to x 997 or less; the hole in floor-1 follows it. The corner had been at (998, 1076) because compose otherwise pulled the free end of wall-15 onto the hole and slanted the wall. So wall-15 now runs up to (998, 1075) and back to the cell wall at (998, 1086): it has no free end, and it stands straight in the preview.","changed":["wall-52","floor-1","wall-15"]},
{"id":"F003","reply":"fixed","text":"The bend north of y 830 is now floor-2 in context and ends at y 768, where the data ends. floor-1, wall-1 and wall-2 stop at y 830, and the 32 px beyond the data are gone. compose judges the way covered and dashes its sides. I left that to compose and set no data-covered; I cannot see 200/2 from here, so please check that it is dashed there too.","changed":["floor-1","floor-2","wall-1","wall-2"]}],open('out/replies.json','w'),indent=1)
p='out/report.md'; s=open(p).read()
s=s.replace("# Garlaige Citadel, map 200/1, round r0\n\nThere was no feedback and no finding. The whole map","""# Garlaige Citadel, map 200/1, round r1

## This round
- F001, fixed: the tail of the hole at (995, 1077) runs straight south as in the data. The end of wall-15 beside it is drawn so that compose no longer pulls it onto the hole.
- F003, fixed: the bend past the exit is the faded way, from y 830 to y 768, as on 200/2. compose dashes its sides; whether 200/2 has them dashed too is for the reviewer to check.
- Nothing else changed.

## The drawing as a whole
The whole map""")
s=s.replace("- The bend in the entrance corridor, the open gate","- The bend past the exit, the open gate")
open(p,'w').write(s)
