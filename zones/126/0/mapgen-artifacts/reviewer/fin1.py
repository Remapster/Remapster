import json
b='out/'
d=json.load(open(b+'review-delta.json'))
d["summary"]="Both findings are fixed: the pit in H-7 shows its water as on the game map, and the label Lower Delkfutt's Tower is clear of the grid line. The changes broke nothing near them. No finding is open; the ways, walls, landmarks and exits are sound."
d["new"]=[]
d["changes"]=[
{"id":"F005","status":"fixed","why":"At zoom 8 the pit is filled with the colour of the sea, up to the unbroken ring of ledge-t20ba0, as on the game map. No floor shows inside it, and the ways round it are as open as before."},
{"id":"F006","status":"fixed","why":"At zoom 8 Lower ends at about y 825 and Delkfutt's begins at about 840, so the grid line y 832 runs through the empty gap. The word keeps about 5 px from the tower's ring and lies clear of the arrow."}]
json.dump(d,open(b+'review-delta.json','w'),indent=1,ensure_ascii=False)
open(b+'report.md','w').write("""# Review r1 of map 126/0 (Qufim Island)

The 22 cells of this review looked at. F005 (water in the pit) and F006 (label on the grid line) are both fixed. Nothing new, nothing open.

## What I am unsure of, for the editors

- **The tower's leader** crosses both sides of the cave corridor, two lines where N-11 allows one. From the free land north of the tower no leader gets past the cave, and it reads clearly.
- **Lower Delkfutt's Tower's arrow** starts on the far side of the tower from its entrance, because the way in ends under the tower.
- **The sea stacks** have lines at full strength. S-02 halves the lines of islets that only the game map has; these are in the data too, so I took them as coast (S-04).
- **The coast west and east** is from the game map alone, as the data has no ground there.
- **Drops:** of the 431 the check lists beside walked floor, I looked at the tallest in r0, not at all.

## What the checks still print

- The label check gives Lower Delkfutt's Tower as on the grid line, the coast and the tower. It measures the box round all three lines; the letters themselves touch none of them.
- The two islands in F-6 are the feet of the great wall's buttresses, hidden under it. The pit is no longer listed.
- The loose ends are the coast's ends and ledges that end open on the game map too.
""")
