import json
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='one-way-arrows':
        e['text']="Three red arrows, one at each lip where a tunnel ends high in a round chamber's wall: people drop into the chamber and cannot walk back. The game map shows neither lips nor arrows. They have 0.6 of the stencil's size, so that they lie on none of the free-standing boulders the floorplan now has. They are turned a little away from the tunnel's own direction for the same reason."
    if e['id']=='no-stairs-no-objects':
        e['text']="No stairs: the climbs show no lines across them in the texture, so they are ramps. The boulders and columns are the cartographer's outlines (free-rocks); the decor adds nothing to them."
    if e['id']=='west-hole-no-arrow':
        e['text']="The hole in the northwest wall of the west chamber has no red arrow: nobody reaches it, as the cartographer's entry west-hole says."
h=[e for e in h if e['id']!='tunnel-step-arrows-done']
h.append({"applies_to":{"box":[850,780,1080,1150]},"for":["reviewer"],"id":"tunnel-step-arrows-done","text":"Three small red arrows for the remark tunnel-step-arrows, at ledge-5 (G-6, size 0.35), ledge-6 (G-9, 0.45) and ledge-7 (H-9, 0.45). Each keeps 2.1 to 2.5 px of floor to the nearest wall line; only the ledge is crossed."})
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write("""# Crawlers' Nest, map 197/16, round r0

- **Findings:** none open.
- **Remark tunnel-step-arrows:** done. A small red arrow crosses the step in the tunnel at each of the three places: G-6 (size 0.35, north-east), G-9 (0.45, south-east) and H-9 (0.45, south-east). 2.1 to 2.5 px of floor stay free to the nearest wall line, and no arrow touches a wall.
- **The three older red arrows**, at the lips of the northern, western and southern round chamber: made smaller (0.6 of the stencil's size) and turned. The floorplan now has the boulders in these chambers, and the arrows at full size lay on them.
- **Water, landmarks, woods, stairs:** none, as before. The game map shows none, and the tunnels are ramps.
- **Labels:** unchanged. The game map's one name, Rolanberry Fields, stands clear.

## Unsure

- The western lip's arrow runs between two boulders, with about 2.7 px free.
""")
