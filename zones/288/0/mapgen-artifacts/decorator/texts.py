import json
G=[f"tree-{i}" for i in range(1,24) if i not in(10,13,14)]+["great-tree-crown"]
C=[f"trunk-{i}" for i in range(1,38)]+["tree-10","tree-13","tree-14"]
json.dump([
{"id":"F003","reply":"fixed","changed":G,"text":"All 21 are rm-tree-giant now, seven of them mirrored, in sizes from 0.9 to 1.1. The great tree's outline is unchanged. Small changes for the ways: tree-5, tree-7 and tree-9 are no longer mirrored, so that their crowns keep off the way to their east; tree-5 stands 2 px and tree-15 3 px to the side; tree-11 stands 3 px up and 1 px east, clear of the crystals in the ring below it; tree-5, tree-7, tree-9, tree-15, tree-16 and tree-20 are a little smaller than the size of the conifer there would give. I looked at the ways behind tree-2, tree-15, tree-16, tree-17, tree-21 and tree-22: each can be seen to go on at both sides of the crown. The crowns of tree-15 and tree-16 still cover a piece of the narrow south way, as on the game map."},
{"id":"F004","reply":"fixed","changed":C,"text":"All 37 trunks and the three trees in the closed rings are rm-crystal-cluster now, in sizes from 0.92 to 1. The ids are kept. The ten at narrow ways and trunk-18 have their foot farther back on the land, with the tip no higher than before; trunk-18 ends below y 1276. For that, trunk-2, trunk-18, trunk-34 and trunk-36 also moved 3 to 11 px sideways, onto the land behind their bite. So the feet of these eleven are behind the bite, not in it. trunk-29, trunk-31 and trunk-32 moved 2 to 6 px and no longer overlap; trunk-22 moved 2 px west, away from the crown of tree-15."}],
 open("out/replies.json","w"),indent=1)
h=[e for e in json.load(open("out/handoff.json")) if e["id"]!="trunks-on-walls"]
for e in h:
    if e["id"]=="trees": e["text"]="A tree-giant stands at each of the 20 trees the game map draws with a clear crown, its foot in the bite of the wall. The crowns reach over walls and ways, as on the game map. A crystal-cluster stands at each of the 37 places where the game map shows a trunk without a crown, and in the three closed rings at (1011, 1044), (851, 1324) and (884, 1363). The ids trunk-1 to trunk-37, tree-10, tree-13 and tree-14 are kept from before. Eleven clusters (trunk-2, 5, 6, 9, 15, 18, 26, 28, 34, 36, 37) stand farther back on the land than their bite, so that they do not close a narrow way or cover the south pit."
    if e["id"]=="great-tree": e["text"]=e["text"].replace("with one conifer in it","with one tree-giant in it, whose crown rises above the outline")
json.dump(h,open("out/handoff.json","w"),indent=1)
open("out/report.md","w").write("""# Escha - Zi'Tah, map 288/0, decorator, r0

There were no remarks. This run is for the ticket about the big trees and the crystals.
F003 (the big trees are conifers): fixed, all 21 are tree-giant.
F004 (bare trunks in place of crystals): fixed, 40 crystal-clusters stand there, three of them in the closed rings.

## Drawn
- 20 giant trees where the game map draws a tree with a clear crown.
- The great tree east of the east clearing, as a landmark: its outline with one giant tree in it. It is in the data, not on the game map.
- 40 crystal clusters where the game map draws a trunk without a crown. Eleven stand a little back from their bite, so that the way or pit beside them stays clear.
- No water: the game map shows none. No stairs, exits or labels: the game map prints no place names, and the brief lists no exits.

## Unsure
- The crowns of tree-15 and tree-16 cover a piece of the narrow south way. It can be seen on both sides of each.
- The crystals stand where the game map has its trunks, as F004 asks. I checked in 3D at one spot, near (740, 725), that there are crystals beside a trunk, not at all 40.
- The great tree is an addition. The west side of its trunk is estimated, as the ground hides it.
- The brief lists water in the four pits and in very small spots. I left all of it out.
""")
