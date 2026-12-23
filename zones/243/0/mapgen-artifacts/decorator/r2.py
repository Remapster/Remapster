import json
p='out/labels.json';L=json.load(open(p))
for l in L['labels']:
    if l['id']=='exit.residential:zmrm':
        l.pop('arrow',None)
        l['anchor']={'map':[1181,1273]}
        l['label'].update(offset=[346,135],align='left',valign='middle',wrap=260)
        l['leader']={'points':[[309,135]],'shape':'straight','start':'dot'}
        l['note']='exits.json; gamemap: printed at (1656, 1450) with a leader to the lifts; moved up into the row above the grid line y 1472'
json.dump(L,open(p,'w'),indent=1)
p='out/handoff.json';H=json.load(open(p))
for h in H:
    if h['id']=='residential-label-over-ring':
        h.update(id='residential-label-leader',text="Residential Area stands east of the outer ring with a leader to the lifts, as on the game's map and as F010 asks. The leader takes the place of the exit arrow, so the name is far from its exit on purpose (F008).")
json.dump(H,open(p,'w'),indent=1)
json.dump([{"id":"F010","reply":"fixed","text":"Residential Area now stands in the clear ground east of the outer ring, between the grid lines y 1344 and 1472, with a leader that ends on the lifts at (1181, 1273). The leader crosses the arc and the rings, as on the game's map, and replaces the arrow that touched wall-t609ed. The arc and the lifts are unchanged.","changed":["exit.residential:zmrm"]}],open('out/replies.json','w'),indent=1)
p='out/notes.md';s=open(p).read()
s=s.replace("- Unsure: Residential Area lies over the two arc lines; a grid","- Unsure: a grid").replace("the exit names sit by their exits,","Upper Jeuno sits by its exit,")
s+="\n# Round 2\n- F010: Residential Area moved off the arc to the clear ground east of the outer ring, with a leader to the lifts in place of the arrow.\n"
open(p,'w').write(s)
