import json
f=lambda id,who,text,box,meant=False:{"id":id,"for":who,"text":text,"applies_to":{"box":box},**({"meant":True} if meant else {})}
D,R="decorator","reviewer"
isl="A separate ground with empty air round it, as in the data and on the game map. Drawn as open floor with walls, not as a room, although the brief calls some of it floor behind a door. No way leads to it on the map."
H=[f("island-east",[R],isl,[1187,483,1787,955],True),
f("island-southeast",[R],isl,[1222,995,1723,1438],True),
f("island-south",[R],isl,[931,995,1250,1565],True),
f("island-north",[R],isl,[734,454,1309,797],True),
f("spire-ground",[D,R],"The ground round the Spire of Vahzl lies past exit z0m0. It is on floor-L0 with paler lines (data-unreached), not on context: as context, compose faded out the south lobe, or left a gap in the neck, and the game map shows the whole ground. The floor is whole under the tower; the tower itself is yours to add, centre about 800,1216, radius about 62 px. The exit label now lies over the outline.",[670,1056,930,1362]),
f("pits",[D,R],"The five openings in the grounds drop into empty air, so they are pits, not holes. Beside four of them is a small gap in the ground, about 10 px wide, drawn as a pit as well.",[972,652,1397,1397]),
f("door-platforms",[D,R],"The three round platforms behind doors _0m0 (416,736), _0mc (1248,1056) and _0md (1760,736) have full-strength lines: the walkable floor takes them in, although the surveyor found no way for players onto them. On each stands a kiosk about 12 px wide, left out of the walls: a landmark, if wanted.",[384,700,1800,1092]),
f("ruins",[D,R],"Straight lines inside the western ground are ruined brick walls that block the way, with two real doorways at 598,829 and 627,838. Their free ends are meant. Shorter wall pieces, posts and the feet of arcades are left out.",[520,718,768,904]),
f("rocks",[D,R],"The six small closed outlines without a fill are rocks of 50 square yalms or more. Smaller rocks and all trees are left out. The snow patches are plain floor and have no line.",[1275,1134,1663,1350]),
f("narrow-rim",[R],"Between the big pit and the outer edge the ground is only a few px wide in the data. It is not a mistake.",[1300,718,1340,760])]
json.dump(H,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Promyvion - Vahzl, 22/0, round r0

There were no remarks and no findings.

## What is drawn

- Five separate grounds as natural floor with natural walls, along the traced lines with fewer points. No way is drawn between them, as the data has none.
- Five openings as pits, and the small gap beside four of them as well.
- The gates at the three doors and at the exit: built walls, open as wide as the door.
- The big ruined walls in the western ground, with their two doorways.
- The six largest rocks in the southeastern ground (50 square yalms or more).
- The ground round the Spire of Vahzl, with paler lines, as nobody walks there.

## Left out on purpose

- The traced lines round snow patches and paving, which have no drop.
- Posts, arcade feet, short wall pieces, smaller rocks, trees, and the kiosks on the round platforms.
- Rooms: the two eastern grounds the brief lists behind doors are open ground on the game map.

## Unsure

- Whether players can get onto the three round platforms behind the doors. The walkable floor takes them in, the surveyor found no way. If not, their lines should be paler.
- The Spire's ground is on floor-L0, not on context as usual past an exit, because the fade cut off its south lobe or broke the neck.
- The size at which a rock deserves a line. The limit of 50 square yalms is my choice.

## Checks

- reach: the four grounds without an exit show as islands; that is how the zone is.
- doors: the three real doors are open; the other eleven lie in the floor.
- lint: eleven free ends, all of ruined walls.
- drops: those without a line that I looked at are posts, trees, smaller rocks, short wall pieces and the kiosks. I did not look at each of the 300 or so.
''')
