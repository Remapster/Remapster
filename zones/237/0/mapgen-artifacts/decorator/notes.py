import json
p='out/handoff.json'; h=json.load(open(p,encoding='utf-8'))
for e in h:
    if e['id']=='cannon-is-a-trench':
        e['applies_to']={'box':[1011,1005,1135,1043]}
        e['text']=("The great cannon is an open channel in the 3D view, and the brief lists it under \"Hollows with water\". It is filled as a pond, and its edge is the cartographer's wall-27. "
          "The game map and the 3D view show no water there: the fill rests on the brief alone. West of x 1062 a brick vault covers the channel, so that part has the paper colour, as a landmark. "
          "The three small blocks at x 1069 to 1081 and the pointed stone end are in the 3D view. What decor-check reports for the cannon and its blocks on wall-27 and wall-t282d0 is meant.")
    if e['id']=='cid-label-moved':
        e['applies_to']={'box':[767,990,962,1058]}
        e['text']+=(" Its dot is at (938,1027), as remark cid-dot asks. leaders reports it as 20.8 px off the data floor of room 300: that floor is only a sliver at (917,1040) to (923,1045), and the dot lies on the drawn floor of the lab. "
          "The leader crosses the dashed wall-4 at x 922 on its way in; the remark's place and straight line ask for that.")
json.dump(h,open(p,'w',encoding='utf-8'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
open('out/report.md','a',encoding='utf-8').write('''
## Run of 2026-12-31, r0

- Remark cid-dot, done: the dot of Cid's Lab is at (938,1027), in the middle of the lab. The leader is straight along y 1027 and goes in through the open door. The name has not moved.
- The cartographer's handoff on the cannon, done: its channel is now filled as a pond, and its sides lie on the new wall-27, so that no second line runs beside it. The vault over its west end, the pointed stone end and the three blocks are drawn from the 3D view.
- The new wall pieces at the step of the deck (x 1342) are the cartographer's. They meet the ends of the stairs' side walls, and the stairs stay open.
- Nothing else has changed. This replaces "No water" and the line on the cannon in the first report above.

Unsure of:
- the water in the channel: only the brief's data has it, the game map and the 3D view show none
- the three small blocks at the channel, which the game map does not draw
''')
