import json,re
s=open('scratch/build.py').read()
lip={k:eval(re.search(rf'^lip{k}=(.*)$',s,re.M)[1]) for k in('NE','SE','NW')}
t=lambda p:' '.join(f'({x},{y})' for x,y in p)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='ponds': e['text']=("The three side caves are ponds (F001). floor-1 ends at the shore in each mouth, and no wall runs along it on purpose: the thin edge comes with the water. The shores have new points this round (F003), between the same ends, up to 2 px off the old ones. Decorator: move the shore side of the ponds and their edges onto these points, so that no gap or overlap stays. "
     f"pond-northeast: {t(lip['NE'])}. pond-south: {t(lip['SE'])}. pond-northwest: {t(lip['NW'])}. "
     "The rock walls wall-1 and wall-2 round the two large ponds are pale on purpose (F004, data-unreached), as nobody can walk in there; wall-3 round the small pond keeps its full strength. The rock pillars in the two large ponds are not drawn.")
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([
{"id":"F003","reply":"fixed","text":"The three shores on floor-1 are soft bends of eight points each, between the same ends on the walls and at most 1.6 px off the old line. The handoff lists the new points, for the decorator to move the ponds and their edges onto.","changed":["floor-1"]},
{"id":"F004","reply":"fixed","text":"wall-1 and wall-2 carry data-unreached=\"1\" and show pale in the preview. They begin and end at the mouths, so the walls beside the walked floor keep their full strength, and so does wall-3.","changed":["wall-1","wall-2"]}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace('round r1','round r2')
r=re.sub(r'\*\*F001, fixed\.\*\*.*',"**F003, fixed.** The shores of the three ponds are soft bends now, at most 1.6 px off the old line, with the same ends. The decorator's ponds and their edges have to follow the new points, which are in the handoff.\n\n**F004, fixed.** The rock walls round the two large ponds (`wall-1`, `wall-2`) are marked as unreached and show pale. The small pond keeps its full wall.\n\nNothing else in the drawing changed. F001, from the round before, stays as it was settled: the three side caves are ponds.",r)
open('out/report.md','w').write(r)
