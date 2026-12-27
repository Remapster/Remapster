import json
p='out/handoff.json';h=json.load(open(p))
for e in h:
    if e['id']=='road-to-gate':
        e['text']="G-9: the road ends just short of the shut gate, as on the original. The game map still shows the way going on south of it; it is left out here, as E-11 asks, and no decor or name lies there."
h.append({"id":"sea-name-on-grid-line","for":["reviewer"],"applies_to":{"box":[523,1505,1029,1672]},"text":"The label check reports that the grid line y=1600 runs through Sea of Zafmlug: it touches the foot of the word OF. The name keeps the original's position and line breaks, which were given (N-14), so it was not moved."})
json.dump(h,open(p,'w'),indent=2)
open('out/report.md','w').write("""# Dynamis - Valkurm (39/0), decorator, round r0

No remarks and no findings were open. The decor and the labels are unchanged in this run; only the handoff and this report are new.

## Checked against the game map and the texture
- L-6 and M-10: the three wrecked boats each, drawn in the last run, still fit the walls, and the gap between them stays open.
- G-9: the road ends at the shut gate. Nothing of the decor lies behind it, where the floor is now left out.
- B-8, K-5 and L-11: the exits are gone, and there are no exit labels or arrows.
- Sea, palms, roads, dunes, outpost and the four labels: as on the original.

## Unsure
- Sea of Zafmlug: the grid line y=1600 touches the foot of "OF". The position is the original's, so I left it.
- The boats are 1 to 3 px larger than in the data. At true size their outlines close up into spots.
- This zone's own game map prints no place names. The four names come from the original's game map.
- The checks list two things that the original has too, left alone: the outpost's fill lies on its own wall, and the Outpost leader ends on the outpost, which is not floor.
""")
