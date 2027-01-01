import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map now has its title, whole and at the top, with clear paper between it and the bamboo. The arena reads at once: one calm, closed rim, bamboo on every side and open grass inside, with the boulder in the southwest. Nothing is raised."
d['remarks']={"decorator:ticket-2026-12-31":"followed"}
d['new']=[]; d['changes']=[]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 292/102, Reisenjima Henge (regeneration ticket)

The map has its title now: REISENJIMA HENGE with Map #2, in rows 1 and 2, clear of the bamboo. The bamboo on the north is narrower for it, but still a closed wood. There are no findings.

## The ticket

- ticket-2026-12-31: followed. The scroll spans about x 625 to 1423 and ends at about y 230; the bamboo below it begins at about y 237. Nothing touches.
- The rim is the same line as before, and the boulder (F001, F002) is still as it was when settled.

## Routes

There is no exit, passage or named place, so the walk starts on the arena's floor.

- From the middle (H-8) north to the rim (B-3 to K-3): open floor, closed rim, bamboo and then the title behind it. Nothing raised.
- From the middle east to the rim (L-4 to L-12): closed. The bulge at L-9 follows the unseen wall. Nothing raised.
- From the middle south to the rim (D-13 to K-13): closed, along the unseen walls at D-13 and G-13. Nothing raised.
- From the middle west to the rim (A-4 to A-11): closed. Nothing raised.
- From the middle southwest to the rock (B-13, C-13): the way ends at the rim, and the shape behind it reads as a boulder. Nothing raised.

## Checks

- lint, reach, doors, drops, labels, leaders and decor-check found nothing. The closed rim is meant (handoff rim-closed), and the brief lists no exit.
- The ground outside the rim is out of reach and is drawn as paper with bamboo, not as floor.
- There is no game map here, so there was none to compare with.

## Unsure

- The grid line at y 192 runs through "Map #2" under the title. N-05 keeps labels between the grid lines, but mapgen places the title itself (N-12), so it is not raised.
- On the west side the rim stands up to about 2.5 yalms past the edge of the floor data, at the bamboo stems. Nobody has tried in the game where people are stopped there.
- The bamboo on the west (A-5 to A-10) is thinner than on the other sides, as the frame leaves little room. Not raised.
""")
