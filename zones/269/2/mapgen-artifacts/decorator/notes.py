import json
p='out/handoff.json'; d=json.load(open(p))
for e in d:
    if e['id']=='no-names':
        e['text']="labels.json is empty: the game map prints no name but the title, and the brief has no exit with an id. The two teleports are in the entries teleport-276-arrival and teleport-265-name."
d+=[
{"id":"teleport-276-arrival","for":["reviewer","editor"],"applies_to":{"box":[1092,740,1148,792]},
 "text":"ticket-2026-12-31 asks for the name Ra'Kaznar Inner Court here. It is not placed. N-02 (Akaden and Spalose, 2026-12-30) ends: 'Teleports inside the zone and places of arrival have none.' The ticket leaves that sentence out, and the brief marks this point 'people only arrive here; Teleport from' (set by hand). The remark is by Bev, so the editors' rule counts more. If an editor wants the name all the same, or the mark is wrong: type door, anchor 1120,768, offset -88,-2.6, wrap 143 is clear of walls and grid lines."},
{"id":"teleport-265-name","for":["reviewer","editor"],"applies_to":{"box":[645,1120,700,1180]},
 "text":"The brief marks the teleport to Morimar Basalt Fields (265) at 672,1153 'people only leave here; Teleport to' (set by hand). By N-02 this one should have its zone's name, and the map has none. It is not added, because ticket-2026-12-31 says that nothing else needs to change. Please decide. A place that is clear: type door, anchor 672,1153, offset -90,-2.6, wrap 169."}]
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write("""# Decorator, map 269/2 (Moh Gates), r0 of the ticket run

## Remarks

- ticket-2026-12-31, not done: the name "Ra'Kaznar Inner Court" is not placed. N-02 (Akaden and Spalose, 2026-12-30) also says "Teleports inside the zone and places of arrival have none", which the ticket leaves out. The brief marks the point at (1120, 768) "people only arrive here; Teleport from". The remark is by Bev, so the editors' rule counts more.

Nothing on the map changed: `decor.svg` and `labels.json` are as they were, both empty.

## For an editor to decide

- Morimar Basalt Fields (265) at (672, 1153), E-9: the brief marks it "people only leave here; Teleport to", so by N-02 it should have its name. The ticket does not ask for it and says nothing else needs to change, so it is not added.
- Both marks in the brief were set by hand. If the two directions are swapped, the ticket is right about Ra'Kaznar Inner Court. I could not check the directions against anything else here.
- A clear place for either name is in `handoff.json`.

## State of the decor

- No shapes: the three lava pools, the only landmarks of the game map, are the cartographer's pits.
- No stairs: the slopes are bare rock, so ramps. No water on this map.

## Unsure

- The walkable data has floor in the three pools. If people do walk on the lava, a pit would not fit, here or on 269/1.
""")
