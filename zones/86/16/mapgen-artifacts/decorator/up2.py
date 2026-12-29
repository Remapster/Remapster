import json
p='out/handoff.json'; h=[e for e in json.load(open(p)) if e['id']!='lake-pillar-shown']
for e in h:
    if e['id']=='dips-no-water': e['text']=e['text'].split(' The same goes for')[0]
    if e['id']=='no-labels-no-stairs':
        e['id']='no-labels'; e['text']="labels.json is empty on purpose: the game map prints only the title, and the map has no exits, only passages to other maps of the zone."
h.append({"id":"hall-steps","for":["reviewer"],"text":"The six step lines on the way down to the hall stand for the bands of rock across the slope, as F003 asks. The game map shows none. They run from wall to wall, over the rock at both sides too.","applies_to":{"box":[974,1160,1016,1193]}})
json.dump(h,open(p,'w'),indent=1)
ids=["stair-hall-%d"%i for i in range(1,7)]
json.dump([
{"id":"F003","reply":"fixed","text":"Six thin step lines now run across the slope from wall to wall, along the rock bands of the texture and square to the climb. I cannot see the other five maps from here, so please check that the look matches theirs.","changed":ids},
{"id":"F006","reply":"fixed","text":"lake-pillar is taken out; the south lake is plain water.","changed":["lake-pillar"]}],open('out/replies.json','w'),indent=1)
open('out/report.md','w').write("""# Everbloom Hollow, map 86/16: decorator, round r2

No remarks.

- F003, fixed: six step lines across the slope down to the south hall, along the rock bands in the texture.
- F006, fixed: the pillar in the south lake is taken out. This goes before F002, which was about its shape.
- The floorplan changed at the dips and round the south lake. The water still fits its walls and needed no change.

The whole decor:

- Water: the two underground lakes, in the pond colour, from the shore line to the rock wall.
- Stairs: the six lines on the slope to the hall.
- Labels: none. The game map prints only the title, and there are no exits.
- Left out: water at the three sandy dips, the three pillars in the south lake, and the plants on the cave floor.

Unsure:
- Whether the steps look like those of the zone's other maps, which cannot be seen from this folder.
- Pond green or lake colour for the two lakes. The game map is green there; the brief calls them lakes. All maps of the zone should have the same.
""")
