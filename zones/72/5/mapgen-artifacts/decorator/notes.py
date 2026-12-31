import json
p='out/handoff.json'; d=json.load(open(p))
d=[e for e in d if e['id'] not in('arrows-set-back','platforms-and-pillars','whitegate-name')]
d+=[{"id":"platforms-and-pillars","for":["reviewer"],"applies_to":{"box":[800,940,1370,1240]},
"text":"The game map draws none of these. The six teleporter platforms are the stencil teleporter-aht-urhgan at 20 px, as platform-stencil asks; their blue disc comes with the stencil and is no water. The two round and two three-sided pillar bases in the chambers and the four round bases in the east hall come from the texture map and keep the paper colour."},
{"id":"whitegate-name","for":["reviewer"],"applies_to":{"box":[1300,1075,1550,1200]},
"text":"New by N-02: the platform in the east hall has the name Aht Urhgan Whitegate, type door. The brief's table of exits has a Runic Portal to that zone on each side of the platform, at (1351, 1061) and (1351, 1129), set by hand; that both mean this platform is my reading. The third entry to that zone, (1180, 1105), is the marker assault_seal, with no word on a portal, so it has no name."}]
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write("""# Decorator's report, 72/5, round r0

## Remarks

- **no-drop-halls**: done. The three red arrows were already gone from `decor.svg` when this run began. None is drawn anywhere on the map, and the ledge lines are untouched. The old handoff entry on the arrows is taken out.
- **platform-stencil**: done. The six platforms are the stencil `teleporter-aht-urhgan`, upright, set at 20 px in place of 24, on the six middles given. The twelve old shapes are out. The east one moved 1 px, to x 1349.

There were no open findings.

## Also changed

- **Aht Urhgan Whitegate**: a new small, pale name at the platform of the east hall. Rule N-02 (2026-12-30) asks for the zone's name at a teleport to another zone. Its leader goes round the end of the ledge and crosses only the hall's south wall. The four teleporters inside the zone get no name.

## Kept

- Seven flights of stairs, eight pillar bases in the paper colour, and the name Nyzul Isle where the game map prints it.
- No water and no exits on this map.

## Checked

The preview of the whole map beside the game map, and the platforms, the north chambers and the east hall close up over the texture. `decor-check`, `labels` and `leaders` report nothing.

## Unsure

- The brief puts the Runic Portal at two spots set by hand, one on each side of the east platform. I take both for that platform.
- The third entry to Aht Urhgan Whitegate, at (1180, 1105), is an assault marker. It has no name.
- Nyzul Isle stands under the title on the game map. If mapgen's title takes it in, the label should go.
- The spots (1322, 1066) and (1322, 1110), handed on as probable lifts, show level floor in the 3D view of the last run. They have no shape and no label.
""")
