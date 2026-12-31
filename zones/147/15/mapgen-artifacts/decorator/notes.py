import json
h=[e for e in json.load(open('out/handoff.json')) if e['id'] not in ('burnt-hole-left-out','two-dome-labels')]
for e in h:
    if e['id']=='no-decor':
        e['id']='little-decor'
        e['text']=e['text'].replace('decor.svg has only the two red one-way arrows, on purpose. The game map draws only tunnels and chambers here: no water','decor.svg has only the burnt hole and the two red one-way arrows, on purpose. Beside them the game map draws only tunnels and chambers here: no water')
h+=[{"id":"burnt-hole-drawn","for":["reviewer","cartographer"],"applies_to":{"box":[1465,810,1655,1030]},
"text":"The burnt hole is drawn as the remark burnt-hole asks: two fills on landmarks, burnt-hole-rim under burnt-hole. It is burnt into the paper and is no drop, so it has no outline, no hole mark and no arrow. It covers the faded ends of the two ways to Qulun Dome on purpose. This takes the place of the earlier handoffs that left it out."},
{"id":"one-dome-name","for":["reviewer"],"applies_to":{"box":[1450,980,1755,1072]},
"text":"The exits z432 and z434 share one name, as the remark one-name-below-hole asks. A label has only one leader, and compose prints the name of exits.json for an exit that has no entry. So exit.zone_line:z434 stays in labels.json with an empty text, and has only the slanted leader. svgq.py leaders calls both leaders NOT OK, and that is expected: the slanted one stops before the way and meets the shared name, as asked; the upright one has a point at (1665, 1025), 8 px below where compose would end it, so that it reaches near the name, and svgq takes the way back for a hook. It shows as one straight line."}]
json.dump(h,open('out/handoff.json','w'),indent=2)
open('out/report.md','w').write("""# Beadeaux, map 147/15, decorator, r0

This run is for the regeneration ticket: two new remarks, no findings.

- **burnt-hole**: done. The burnt hole of the game map lies on the paper as two fills, the brown rim about 3 px wider all round and the dark hole on it. All points of the remark are kept, with small tears of 1 to 2 px between them. No outline and no mark. It covers the ends of both ways and touches no chamber and no other tunnel. The red arrow in L-8 is 5 px lower and also 0.7 px farther east, at (1505.5, 1015): at x 1504.8 its head all but touched the west wall.
- **one-name-below-hole**: done. The name in two lines and the brown arrow are gone. The one name below the hole has two short, straight leaders: a slanted one without a dot from (1526, 1036) to (1515, 1026), and an upright one from (1665, 1025) to a dot in the middle of the way from the east, at (1665, 992). The name moved 3 px east and 4 px down, to keep 3 px from the rim.
- **The rest** is as it was, the exit in H-7 too.

Unsure of:

- The exit z434 keeps an entry in labels.json with an empty text, which has only the slanted leader. Without the entry compose prints a second Qulun Dome over the tunnels. The preview shows it right; I could not try the finished map or the addon.
- The grid lines show faintly over the hole, as compose lays them on top.
- Both red arrows have the least size allowed (0.3), and only about 1 to 1.5 px stay free on each side of the head, where the style guide asks for about 2.
- The passage to map 147/1 at (1471, 1008) is also marked as one way, people only leave. It has no red arrow, as no remark asks for one.
- The two steam vents in the east chamber are left out, as the game map does not show them.
""")
