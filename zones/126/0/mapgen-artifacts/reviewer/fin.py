import json
p='out/review-delta.json'
d=json.load(open(p))
d["summary"]="The map is sound: ways, walls, landmarks, names and all three exits are as the data and the game map have them. The ticket's two points are met: the hole in H-7 is water, so it rightly has no pit fill, and the sea goes on under Sea of Shumeyo toward the map's edge with soft fades. One blemish is new: two faint ledges stop just short of Delkfutt's Tower."
d["new"]=[{"role":"cartographer","cell":"F-6/b1","box":[748,722,772,814],"ids":["ledge-5","ledge-6"],"severity":"low","category":"correctness",
"title":"Two ledges stop just short of the tower",
"text":"ledge-5 ends at (756, 727) and ledge-6 at (756, 809), each about 5 px outside the tower's outer circle (centre (731, 768), radius 43). At zoom 8 a small gap of paper shows between each line and the tower, and the ends are blunt, so they look cut off. W-04 wants a line that meets another to end on it, W-10 a point where it ends in the open. Right: both lines end on the tower's circle, for example with their last point at (754, 732) and (754, 804). Also in: F-6/b4."}]
d["changes"]=[]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 of map 126/0 (Qufim Island)

All 58 cells looked at. One new finding, low, for the cartographer: ledge-5 and ledge-6 stop about 5 px short of Delkfutt's Tower.

## The ticket

- **Pit fill:** not used on this map, and rightly. The only hole, at (1008, 944), has water in the data and the colour of the sea on the game map, so it is water (W-11).
- **Sea name and sea:** the decorator's note gives water-names.json as the source of Sea of Shumeyo's place. That file is not in my folder, so I could compare the place with the game map only: it fits. The sea is drawn on under the name to the edge of the map and fades there, as S-05 asks.

## What I am unsure of, for the editors

- **Ice floes in the water hole.** By the walkable data people can step onto them from the east bank. The map shows plain water there. Nobody has tried it in the game.
- **The tower's leader** crosses both sides of the cave corridor, two lines where N-11 allows one. No leader from the free land in the north gets past the cave, and it reads clearly.
- **Lower Delkfutt's Tower's arrow** starts on the far side of the tower from its entrance, because the way in ends under the tower.
- **Port Jeuno** stands on coloured water. N-06 allows that where the land is crowded; here there is no land near the exit.
- **The sea stacks** have lines at full strength. The data has them too, so I took them as coast (S-04), not as islets only the game map has (S-02).
- **The coast far west and east** is from the game map alone, as the data has no ground there.

## What the checks still print

- **Labels:** Lower Delkfutt's Tower is flagged by the box round its three lines; the letters touch neither the grid line, the coast nor the tower.
- **Reach:** the two islands in F-6 are the feet of the great wall's buttresses, hidden under it.
- **Loose ends:** besides the two ledges of the finding, they are the coast's ends and ledges that end open on the game map too.
- **Drops:** 431 beside walked floor with no line. I read the 40 tallest in the list, not the rest. They lie mostly at the tower, the great wall and the plateaus' rims, whose foot has its line.
- **Decor on walls:** the conduits, the great wall and the tower lie over wall lines on purpose.
""")
