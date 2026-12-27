import json
h=[e for e in json.load(open('out/handoff.json')) if e['id'] not in('green-ways-no-water','green-mud-drawn')]
h.append({"id":"green-mud-drawn","for":["reviewer"],"text":"The green on the sunken ways is asked for by the remark green-mud: it is mud, not water, so the data has none there. It is rm-f-pond on decorations, with no edge line of its own, 2 px inside the cartographer's banks. The footbridges and the four short paved ramps are left out of it. It runs through the gates and up to the mouths of the covered ways, as on the game map. In the west it ends at x 592, before the floor fades out past the exit, because compose does not fade it.","applies_to":{"box":[576,720,1480,1390]}})
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Decorator report, map 92/1 (Beadeaux [S]), r0

- **green-mud**: done. The sunken ways are filled with the green of the mud (`rm-f-pond`, layer `decorations`, evenodd), one path each in the groups `north-west-ways`, `south-west-basin` and `east-ways`. The shapes come from the cartographer's floor of the ways, 2 px inside the banks. The footbridges, the four short paved ramps, the islands, the tower and the high ground have no green.
- **Everything else** is as in the last run: the exit's label and arrow, no stairs (the slopes are ramps), no stencils. The game map has no other names or landmarks.
- **Checks**: `decor-check` finds nothing on a wall. The preview was compared with the game map in all three areas.

## Unsure

- Map 147/1 is not in the sandbox, so the likeness to it follows the remark's words only.
- At the west exit the green ends straight at x 592, as compose does not fade it with the floor.
- Between the four gates and the covered ways the ground is an earth slope, not dark mud. It is green, as on the game map.
- A thin line of floor shows between the green and the banks in places, seen close up. With 1 px instead of 2, `decor-check` reports the green as lying on the walls.
''')
