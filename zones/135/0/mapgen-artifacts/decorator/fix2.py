import json
p="out/labels.json"; d=json.load(open(p))
d["labels"][0]["id"]="exit-name.dynamis-xarcabard"
json.dump(d,open(p,"w"),indent=2,ensure_ascii=False)
json.dump([{"id":"F003","reply":"fixed","text":"The label now reads Xarcabard, the zone this spot leads to by the brief's table of exits. Type, leader and dot are as they were, and the name starts at the same x, near the leader, between the same grid lines. Its note now cites this map's table. The id is still the original's, exit-name.dynamis-xarcabard, so that the label can be matched to it. The handoff no-names-no-water is brought up to date.","changed":["exit-name.dynamis-xarcabard"]}],open("out/replies.json","w"),indent=2)
open("out/report.md","w").write("""# Decorator, 135/0 (Dynamis - Xarcabard), round r0

This map is an alternate of 112/0. The run is for a regeneration ticket: the original changed. There were no remarks and one finding.

- **F003, the name at the way out (J-9): fixed.** It read Dynamis - Xarcabard, as on the original. It now reads Xarcabard, the zone the way leads to. Place, type, leader and dot are as before. The label keeps the original's id.
- **The decor:** unchanged, empty on purpose. The game map draws no landmark or water beyond the walls.
- **The closed ways (castle gate, tunnel to Uleguerand, east road):** no stairs, name or arrow stands behind them.

## Unsure of

- The way out to Xarcabard rests on the brief's table alone, where its position is set by hand and not exact. The game map shows nothing there.
- The name stands close to the east road, which is closed here. It means the way out at the dot, not that road.
- About 40 px north-east of the original's Outpost, near 1050,1090, stands a dark, spired wall between rocks. I take it for one of the zone's ruins. The game map does not draw it, so the map does not either.
""")
