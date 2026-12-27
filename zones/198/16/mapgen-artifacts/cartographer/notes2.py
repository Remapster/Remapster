import json
r=json.load(open('out/replies.json'))
for e in r:
    if e['id']=='F003':
        e['reply']='question'
        e['text']="All six are drawn as pits, wall-2 to wall-7, but your condition is not clearly met. The long sides are too steep to climb: at 1012,564 the ground falls 3 to 4 yalms within 1 to 2 px. At one narrow end of each cleft the height map has a way up from the bottom that is 33 to 39 degrees at its steepest, under the 50 degrees the walkable floor was measured with (frame.json). So people can probably walk out there; the slot is only 2 to 4 px wide, and the data does not prove it. I kept the pits because F004 asks for them as on 198/15, which has the same clefts. If you hold that a cleft people can walk out of is no pit, both maps should change together: here, take out wall-2 to wall-7 and close the floor, or keep only a ledge along the steep sides."
    if e['id']=='F004':
        e['text']+=" On the six: see F003, people can probably walk out at one end of each."
json.dump(r,open('out/replies.json','w'),indent=1)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='cave-clefts': e['text']="Six clefts at the edges of caves are pits now, wall-2 to wall-7, 4 to 5 yalms deep, as on map 198/15. The game map does not draw them. Their long sides are too steep to climb, but one narrow end of each is probably walkable (33 to 39 degrees); the question is with the reviewer under F003. They need no arrow and no label."
json.dump(h,open('out/handoff.json','w'),indent=1)
p=open('out/report.md').read()
p=p.replace("- **F003, fixed:** the six clefts at cave edges are pits, wall-2 to wall-7.","- **F003, question:** the six clefts at cave edges are pits, wall-2 to wall-7, as on 198/15. Their long sides are too steep to climb, but people can probably walk out at one narrow end of each, so the reviewer has to say whether they count as pits.")
p=p.replace("## Unsure\n","## Unsure\n\n- Whether the six clefts are pits at all: the way out at one end is 33 to 39 degrees at its steepest, and the walkable floor was measured with a limit of 50.",1).replace("limit of 50.\n\n-","limit of 50.\n-")
open('out/report.md','w').write(p)
