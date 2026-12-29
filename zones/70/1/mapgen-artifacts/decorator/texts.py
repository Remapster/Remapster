import json
R='out/'
p=R+'labels.json'; d=json.load(open(p))
for l in d['labels']:
    l['note']+='. The leader ends in the middle of the stable\'s side hall, the largest clear floor; on the game map it stops outside the alcove of the same stable.'
    if l['id'] in('stable.bastok','stable.windurst'): l['note']+=' It crosses one corridor; the way of the game map would cross the whole race hall.'
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
H=[{"id":"leaders-bastok-windurst","for":["reviewer"],"text":"The leaders of Bastok and Windurst cross three walls and a few stair lines: their own stable's outline and both sides of one corridor. The corridors and halls close these stables in from the south, where the game map prints the names; the game map's own leaders cross the race halls, which is more lines. The names stand where the game map prints them.","applies_to":{"box":[690,1160,1360,1320]}},
{"id":"leader-ends","for":["reviewer"],"text":"All five leaders end in the middle of the stable's side hall. On the game map they stop just outside the alcove of the same stable. Each name is taken to mean the whole stable, and the side hall has the most clear floor for the dot.","applies_to":{"box":[806,870,1242,1186]}},
{"id":"platforms-left-out","for":["reviewer"],"text":"The low stone octagons in the hub at (1024,1072) and in the five alcoves are left out, as on the game map: people walk over them, and a bare octagon explains nothing.","applies_to":{"box":[883,947,1165,1171]}},
{"id":"strip-ends","for":["cartographer"],"text":"The earth strip of each race hall is closed by a wall at both ends (x 781 and 928, x 1120 and 1267). The game map lets its two lines run out there, open and fading, on all four ends, and the texture's floor ends there at the data's edge without a wall seen from above. Please check if these ends should be open and fade, like the corridor ends.","applies_to":{"box":[775,1270,1273,1298]}}]
json.dump(H,open(R+'handoff.json','w'),indent=1)
open(R+'report.md','w').write('''# Decorator's report, map 70/1, round r0

No remarks and no findings were open.

- Water: none on this map.
- Landmark: the counter with its stove in the hub.
- Decorations: the two counters in each of the five stables, the desk counter, the feed stall in each race hall.
- Stairs: all flights of the handoff, and the four short ones beside each pair of carpets, with two more in the north stable.
- Names: Jeuno, San d'Oria, Al Zahbi, Bastok, Windurst, read from the game map and placed where it prints them, each with a leader. There are no exits.

## Unsure

- The leaders of Bastok and Windurst cross one corridor as well as their stable's outline. No way from the printed place crosses fewer lines.
- All leaders end in the stable's side hall, not at the alcove where the game map's lines stop.
- The low octagonal platforms are left out, as on the game map.
- The ends of the earth strips in the race halls are closed in the floorplan but run out open on the game map. This is in the handoff for the cartographer.
''')
