import json
p='out/decor.svg';s=open(p).read()
a='x="1069.8" y="1049.7" width="33.6" height="12" transform="rotate(0 1083 1056)"'
assert s.count(a)==1
open(p,'w').write(s.replace(a,'x="1069.8" y="1048.7" width="33.6" height="12"'))
p='out/handoff.json';h=json.load(open(p))
h=[e for e in h if e['id']!='one-way-h8']
for e in h:
    if e['id']=='ramps-plain': e['text']+=" The upright step at the foot of each has the cartographer's ledge and a one-way arrow."
h.append({"id":"one-way-h8","for":["reviewer"],"applies_to":{"box":[1068,1046,1096,1066]},"text":"passage-mouth-arrows names three arrows; the fourth, one-way-h8 at (1083, 1055) pointing east, is mine, by E-09. The cartographer drew ledge-6 there, and stops.geojson has the same drop as at the other three (1.9 yalm, down to the east). It differs in one point: there the simulated walker finds some way back up (way_back true), however long. Nobody tried this step in the game. If the editors want only their three, take out this one shape."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write("""# Report, map 68/5, round r0 (regeneration ticket)

- **passage-mouth-arrows**, done: three red one-way arrows, size K 0.3, at the given spots: G-7 at (832, 922) pointing south, G-8 at (901, 1057) pointing west, I-9 at (1152, 1126) pointing north. Each crosses the cartographer's new ledge, tail in the passage, head in the cave.
- **A fourth arrow, not in the remark**: H-8 at (1083, 1055) pointing east, same size. The cartographer drew the same step there (ledge-6) and the data has the same drop, so E-09 asks for it.
- Nothing else changed.

## The decor as it stands

- **One-way arrows**: four, one at the foot of each earth ramp.
- **Ruin**: the one landmark, a half-round stone building against the west cave wall (F-8), paper inside, with one inner line for its thick wall. The game map does not show it.
- **Water**: none drawn. The data has one spot of about 6 by 4 px at the foot of the ruin; no water is seen there.
- **Stairs**: none. The four climbing ways are earth ramps.
- **Trees and other decorations**: none (L-09).
- **Labels**: none. The game map prints no names and the map has no exits to other zones.

Unsure of:

- the arrow at H-8: nobody tried that step in the game, and the simulated walker finds some way back up there, unlike at the other three;
- whether the editors want the ruin, as the game map leaves it out;
- its inner line, which simplifies a wall with three archways shut by roots.
""")
