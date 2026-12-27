import json
p='out/handoff.json';h=[x for x in json.load(open(p)) if x['id']!='north-cave']
for x in h:
    if x['id']=='canal-engine': x.update(text="The engine block east of the canal platform is not on the game map. It is drawn from the texture and the 3D view, to explain the east side. Its west edge lies on the platform's east wall on purpose, which decor-check reports. The two tubs are left out (F004).",applies_to={"box":[1060,1044,1074,1074]})
    if x['id']=='elevator-on-canal': x['text']="The name Elevator stands on the canal with a leader: beside the lift every spot lies on a wall or a grid line. Its text box comes within 1.4 px of the south bank and 1.6 px of the north bank, under the 3 px of N-06; in the preview the letters themselves are clear of both. The leader crosses the hall's wall, the bank's rear wall and the shore line, which svgq.py leaders reports (F003)."
json.dump(h,open(p,'w'),indent=1)
json.dump([
{"id":"F003","reply":"fixed","text":"The leader now crosses the shore line and ends on the water at (1162, 1044), just above the letters. It moved 14 px east, so that it comes down between the l and the t, and its dot 1 px south. The tool always ends a leader 5 px above the text box, which is still on the bank, so the last bend lies on the water and the line runs back over itself from there: the data shows an end at (1162, 1035), the picture one at (1162, 1044). svgq.py leaders counts two walls crossed, the hall's and the rear wall of the bank; the second cannot be avoided with the name on the canal.","changed":["elevator"]},
{"id":"F004","reply":"fixed","text":"Both tubs are taken out; the arms and their gates are clear. canal.engine stays.","changed":["canal.tub-north","canal.tub-south"]}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace("No remarks and no findings to answer.\n","No remarks from the editors. Round r1 is at the end.\n").replace(" **Decorations**: the two tubs at its gates."," The two tubs at its gates were taken out in r1.").replace("- The round cave past the north passage is on the game map but not in the floorplan: handed to the cartographer (north-cave).\n","")
r+="""
## Round r1

- **F003**: the leader of Elevator goes on over the shore and ends on the water above the letters. It still crosses two walls on its way.
- **F004**: the two tubs are out.
- **Floorplan changed**: the cave past the east exit is now whole and its way ends at x 1110, so the arrow and the name Waughroon Shrine moved 32 px east (E-05). The round cave past the north passage is drawn now; it needs nothing from the decorator.
"""
open('out/report.md','w').write(r)
