import json
p='out/handoff.json';d=json.load(open(p))
for e in d:
    if e['id']=='sea-edge-lines':
        e['for']=['cartographer','decorator','reviewer']
        e['text']+=" The sea itself goes on past them: the straight, stepped end of the dark water in the pictures of both trims is no coast and no end of the drawn sea."
    if e['id']=='shakrami-way':
        e['text']+=" The cut also takes a mountain top (182-191, 168-176) that nobody reaches; the game map draws nothing there."
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write("""# Survey of Buburimu Peninsula, 118/0, round r0

Regeneration ticket: names of seas, rivers and lakes stand at the places of `water-names.json`, and the drawn sea goes on under them to the edge of the map. No feedback and no open findings for the surveyor.

`trim.json` is unchanged. The ticket is about names and the drawn sea, which no trim decides, and a changed trim would move the ground under the later roles. The cover passes: 99.7% of `land`, 100% of `sea-caves`, 99.9% of all reached floor.

## Trims

- **land**: the whole open land. The rock roof over the cave way to the Maze of Shakrami is cut away, and palms, trees and bushes are dropped, as their leaves hid ground.
- **sea-caves**: three low ways under the headlands: to Bibiki Bay, to the Labyrinth of Onzozo, and one between the two southern bays. Walkable ground lies over them, so they need their own trim: one flat cut at -15 yalm.

## Changed in this round

- `handoff.json`, `sea-edge-lines`: now also for the decorator and the reviewer. It says that the straight end of the water in the data is no end of the drawn sea.
- `handoff.json`, `shakrami-way`: names the mountain top the cut takes away. It is the one patch the cover lists under "Floor no picture shows" (29.6 square map units). Nobody reaches it, and the game map draws nothing there.

## Unsure

- The Shakrami cut leaves a hole with straight edges in the mountains. It does not touch reached floor, but lines there need care.
- The wall lines of `land` have gaps along some cliffs; the cartographer has to close them.
- About 0.3% of `land` stays hidden: the three sea ways, which `sea-caves` shows, and floor under a few large leaning rocks, which were left standing.
""")
