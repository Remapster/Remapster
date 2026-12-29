import json
W=[155,145,405,360]
c,d,r='cartographer','decorator','reviewer'
H=[
("fallen-trees",[c,d,r],"Eight fallen trees lie high over the paths (6 to 13 yalms up, mesh ke_trunk09), one of them at the box given. The trim removes them: they hide the paths, and the game map draws none. The one piece of level 1 in the brief (P1, px 1050,972 to 1056,1002) is the top of such a tree, not a bridge: draw no bar on floor-L1 and nothing on walls-hidden for it.",[262,242,265,255]),
("trees-removed",[d,r],"All trees, palms, bushes, ferns, vines and the 18 trunks for logging (mesh _felling) are removed, since they cover nearly the whole map. The game map draws woods in the west and middle and palms in the east: take their places from the game map.",W),
("path-edges",[c,r],"The dark earth paths and the four square clearings match the paths of the game map. On both sides stands a rock step, seen as a thin pale line in the texture, then a grass terrace, then a second step. The wall lines follow the step beside the path only in part, and in places only the second one. Take the step beside the path from the texture (view with --filter dark). Tried waist_yalm 0.4, 0.6 and 2: none brings the missing pieces.",W),
("tree-lines",[c],"Some wall lines are V-shaped or run slantwise over a path, for instance at (226, 228), (234, 220), (226, 236) and (263, 243 to 252). Nothing in the texture lies there any more: they go round trunks and fallen trees that the trim removed. They are not walls.",W),
("hilltops",[c,r],"The data counts the grass between the paths, up to about 13 yalms high, as floor people reach. From the pictures the rock steps seem to close it off, and none of the markers I probed lies high on it, but this is not proven, so it is not marked as no floor. The game map draws only the paths and clearings there.",W),
("square-edges",[c],"The ground is built from square tiles. The straight outer ends and the white squares between the paths are where the data has no ground; they are not walls or rooms.",W),
("cave-north",[c,d,r],"The way to Moh Gates (exit z788) is a cave tunnel, cut open here. Its mouth, from about y 168 to 171, lies under the bank; a small piece of that bank is removed so the way shows, which leaves narrow white slits beside it. The slits are no gaps in the ground. The wall line across the way at y 168 is false: the way is open.",[248.5,158,261,171.5]),
("cave-west",[c,d,r],"The way to Moh Gates (exit z786) is a cave tunnel, cut open here. Its mouth, from about x 174 to 177, lies under the bank; a small piece of that bank is removed so the way shows, which leaves narrow white slits beside it. The slits are no gaps in the ground.",[159,262,177.5,279]),
("sea",[c,d,r],"The large grey area in the east is where the game map draws the Senroh Sea, with three bays and a small island at (364, 252). The texture shows its bed, 5 to 11 yalms down, which the data marks as floor nobody reaches. The brief lists only three narrow strips of water at the bays and calls them plain ground; the game map draws sea here.",[345,199,391,321]),
]
json.dump([{"id":i,"for":f,"text":t,"applies_to":{"box":b}} for i,f,t,b in H],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Survey of Yahse Hunting Grounds, map 260/0, round r0

## The trim

One trim, `ground`: the paths, clearings and beach under the trees. No walkable way lies over another, so one is enough.

- **Plants removed by name.** Trees, palms, bushes, ferns, vines, fallen trees and the trunks for logging hid nearly the whole map.
- **Cave ceilings cut** over the two tunnels to Moh Gates, in the north and in the west.
- **A small piece of bank cut** over the mouth of each tunnel, so that tunnel and path read as one way.

A cut at 3 yalms over the whole map, tried first, tore holes in the banks beside low paths. It is gone, and the banks are whole.

## Check

- The cover passes: 99.98 % of the reached floor shows, and there is no patch of 20 square map units or more that no picture shows.
- Nothing is marked as `notfloor` or `scenery`. Marking the plants as `notfloor` took 3808 square map units out of the count, so it was taken back.
- Wall lines: 694, with the default settings. `waist_yalm` 0.4, 0.6 and 2 made no useful difference on an earlier state of this trim, before the two small cuts at the tunnel mouths.

## Remarks and findings

None in this round.

## Unsure

- **The grass between the paths.** The data says people reach it. The rock steps beside the paths look too steep to climb. It stays in the picture and in the count; an editor who knows the zone can say.
- **Wall lines beside the paths** are incomplete, and some go round trees that are removed. The cartographer must take the step beside the path from the texture.
- **The fallen trees over the paths.** I take them for scenery: the game map draws none. One of them is the only level 1 floor in the data.
- **The sea.** The data has almost no water surface there, only the bed.
""")
