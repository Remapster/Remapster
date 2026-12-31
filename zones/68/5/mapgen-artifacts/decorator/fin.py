import json
p='out/handoff.json';h=json.load(open(p))
for e in h:
    if e['id']=='one-way-h8':
        e['text']="passage-mouth-arrows names three arrows; the fourth, one-way-h8 at (1083, 1055) pointing east, is mine, by E-09. The cartographer drew ledge-6 there, and stops.geojson has the same drop as at the other three (1.9 yalm, down to the east). The simulated walker finds some way back up there (way_back true), but E-09 gives a one-way drop in a tunnel its arrow also where another way leads back round. Nobody tried this step in the game."
h.append({"id":"way-out-arrows","for":["reviewer"],"applies_to":{"feature":"one-way-f9"},"text":"way-to-map-3-arrow and way-to-map-2-arrow are both drawn, in the size and turn they ask for, but moved a little. At the exact spots the red of one touched the west wall of the way and the tip of the other touched the fading east wall, and both remarks say that it touches neither. one-way-f9 stands at (827, 1127) in place of (825, 1126), one-way-j8 at (1282, 993) in place of (1285, 992). No ledge lies under either on purpose: it stands on map 3 and on map 2."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write("""# Report, map 68/5, round r0 (regeneration ticket)

- **way-to-map-3-arrow**, done: a red one-way arrow, size K 0.4, turned 125, in the way out to map 3 (F-9). It stands at (827, 1127), not (825, 1126): at the exact spot its head touched the west wall, and the remark wants it clear of both. No ledge.
- **way-to-map-2-arrow**, done: the same arrow, turned -45, where the two north-east ways meet (J-8). It stands at (1282, 993), not (1285, 992): at the exact spot its tip touched the fading east wall. No ledge.
- **passage-mouth-arrows**: done in the last run, unchanged: G-7, G-8 and I-9, size K 0.3.
- Nothing else changed.

## The decor as it stands

- **One-way arrows**: six, one at the foot of each of the four earth ramps, and one in each of the two ways out that the data marks as one-way. The one at H-8 is in no remark; it follows from E-09, as the same step stands there.
- **Ruin**: the one landmark, a half-round stone building against the west cave wall (F-8), paper inside, with one inner line for its thick wall. The game map does not show it.
- **Water**: none drawn. The data has one spot of about 6 by 4 px at the foot of the ruin; no water is seen there.
- **Stairs**: none. The four climbing ways are earth ramps.
- **Trees and other decorations**: none (L-09).
- **Labels**: none. The game map prints no names and the map has no exits to other zones.

Unsure of:

- the arrow at H-8: nobody tried that step in the game;
- whether the editors want the ruin, as the game map leaves it out;
- its inner line, which simplifies a wall with three archways shut by roots.
""")
