import json
p='out/handoff.json'; h=json.load(open(p))
for x in h:
    if x['id']=='rocks-filled':
        x['text']="All twenty rocks with a closed ledge are filled with rm-f-rock, as on map 142/2 (F003): the twelve of F002 and, new in this run, ledge-12 to ledge-19 (rock-12 to rock-19). The game map leaves these rocks out. Each fill lies about 1.5 px inside its ledge, because compose lays it over the line: when a ledge moves, its fill has to follow. The rock pillars stay without fill."
        x['applies_to']['box']=[939,722,1521,1169]
h.append({"id":"ramps-no-stairs","for":["reviewer"],"text":"The two steep tunnels between the caves, here and near (1410, 835), climb without treads in the texture map, so they are ramps and stay plain floor (F-08). The one light line across the tunnel near (1091, 1024) is a seam in the texture.","applies_to":{"box":[1080,1000,1105,1045]}})
json.dump(h,open(p,'w'),indent=2)
open('out/report.md','w').write("""# Report, 142/1 Yughott Grotto, round r0

The ticket asks to bring the map to the style guide of today. No feedback and no findings were open for this role.

- Decorations: the eight rocks that got a ledge in this run (ledge-12 to ledge-19) now have the same `rm-f-rock` fill as the other twelve. The rock pillars have none.
- Water: the west pool stays a pond with a thin edge (S-03, S-04), on the shore of the hole in the floor. The east pool stays plain floor, as the game map shows it (S-01).
- Holes and pits: none on this map, so no arrows.
- Stairs: none. The two steep tunnels between the caves show no treads in the texture map, so they are ramps (F-08).
- Labels: the three exits, checked against the new look and unchanged. Each arrow starts just past the faded end of its road, and all three labels are clear of lines and grid. The game map prints no names inside the grotto, so there are no others.

## Unsure

- The two pools look alike in the texture map, but only the west one is drawn as water. For the east one the cartographer would first have to cut a hole in the floor.
- The arrow to Ghelsba Outpost ends below the last letters of its label, not beside the text: the pool cave leaves no space at its tip.
- The arrows slant 22 to 25 degrees from the direction in `exits.json`, to run on from the drawn tunnels.
- The new rocks are only 7 to 10 px wide. Close up, a hair of floor shows between fill and ledge; at normal size it does not.
""")
