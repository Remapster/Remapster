import json
s=open('scratch/build.py').read()
a="for w in [((839,1062)"; assert s.count(a)==1
s=s.replace(a,"for k,w in enumerate([((839,1062)")
b="((858,1351),(869,1363))]: wall(list(w),None,B)"; assert s.count(b)==1
s=s.replace(b,"((858,1351),(869,1363))],20): wall(list(w),f'wall-{k}',B)")
open('scratch/build.py','w').write(s)
json.dump([
{"id":"F004","reply":"fixed","text":"The ledge is drawn as one natural line from (789, 1240) over (782, 1259) and (787, 1273) to (787, 1294), along the pale rock in the texture map. Both ends are open, so the way through the bay stays open. I then checked the other undrawn drops of 6 yalms or longer beside walked floor. From those I added six field walls, drew two more at full length, and lengthened three ledges.","changed":["ledge-16","wall-20","wall-21","wall-22","wall-23","wall-24","wall-25","wall-t57462","wall-tabbe9","ledge-t4e061","ledge-t92a6a","ledge-15"]},
{"id":"F002","reply":"fixed","text":"The ridge is now a closed outline round each of its two wide parts, with a single line along the narrow part between them, from (1359, 820) to (1367, 855). Two other thin ridges had similar blots: ledge-tf4a20 is now a single line, and the tips of ledge-tebb09 are blunt.","changed":["ledge-t23e6c","ledge-tc7116","ledge-t745fe","ledge-tf4a20","ledge-tebb09"]},
{"id":"F005","reply":"fixed","text":"At both places the lines now share one end point with no step back: (786, 1575) and (792, 1611) in F-12, (690, 1447) in E-11. I looked for the same fault at the other joins of the cliff lines and took out the steps I found there too. The floor edge follows.","changed":["wall-t4530f","wall-ta18f2","wall-t32f73","wall-taa92e","wall-tded46","wall-td07ac","wall-t6d793","wall-t27bbe","wall-t85eea","wall-t1d28b","wall-t40832","wall-t921a3","wall-td4f3e","wall-t7b5f1","wall-tf18b7","wall-t894d7","wall-t4adacx2","floor-1"]},
],open('out/replies.json','w'),indent=1)
p='out/report.md';t=open(p).read()
t=t.replace("- Four free-standing white ridges as closed outlines, and a fifth as part of the cliff.","- The white ridges: closed outlines where they are wide, single lines where they are narrow, and one as part of the cliff.")
t=t.replace(", which I did not go through one by one.",". In round r1 I went through the drops of 6 yalms or longer that lie beside walked floor and away from any drawn line, but not the shorter ones.")
t+="""
# Round r1

- F004: the missing ledge in F-10 is drawn. A check of the other long drops led to six more field walls, two field walls drawn at full length and three longer ledges.
- F002: the long pale ridge is two outlines joined by a single line. Two other thin ridges are cleaned up in the same way.
- F005: the steps back where cliff lines join are gone, at the two named places and at others like them.
- The changes in brief.md are my own handoff notes for the decorator. They ask for nothing in the drawing.
"""
open(p,'w').write(t)
