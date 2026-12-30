import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage']['G-5']='roads join; at zoom 4 rock.1 stands just clear of road.north; walls clean'
d['summary']=("The map reads well: walls, hills, roads and the ways of the pass match the game map and the data, and every way is open. "
 "The change the regeneration ticket asks for is not in it: all six trees are still leafy broadleaf trees. They need the bare tree with the straight trunk, which is what the game map draws.")
d['remarks']={}
d['new']=[{"role":"decorator","cell":"H-5/b3","box":[955,613,1031,676],
 "ids":["tree.1","tree.2","tree.3","tree.4","tree.5","tree.6"],
 "severity":"medium","category":"wrong","title":"the six trees have leaves; this zone's trees are bare",
 "text":("tree.1 to tree.6 use the stencil rm-tree, a broadleaf tree with full crowns. The game map draws bare trees at these places: a tall straight trunk with short twigs. "
 "The regeneration ticket says the trees of zone 15 have no leaves, and L-06 asks for tree-bare in a leafless zone. Right is rm-tree-bare-3, the leafless tree with a straight trunk, for all six, "
 "in its own size (36 by 85 px, up to 5 to 10 % larger or smaller, some mirrored), with each foot where it stands now or nearer to the game map's. "
 "It is about 30 px taller than the old stencil, so check two crowns: with its foot at (1312, 839) tree.4 would reach the edge of road.east at about y 756, so move it down a few px (L-07); "
 "with its foot at (813, 887) tree.3 would reach up into rock.5, so move it a little to the west. The hills, rocks and roads stay as they are. Also in: F-7, J-6, J-7, K-7.")}]
d['changes']=[{"id":"F001","status":"open","why":"The drawing and the brief's points are unchanged: (532, 928), (974, 866) and (1423, 877) still lie behind the wall. It is for the editors; the drawing needs no change."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write('''# Review r0 of 15/0, Abyssea - Konschtat

All 69 cells looked at. One medium finding for the decorator; the older low one for the editors (F001) stays open.

- **The ticket is not met.** No role reran, and all six trees are still leafy (`rm-tree`). The game map draws bare trees with a straight trunk, so I ask for `tree-bare-3`. The ticket's part about burrows is for map 105, not this one.

## Routes

- North end to the south-west road's end, by G-3, G-5, F-7, E-9, F-10: open all along; the road ends in the grass as on the game map.
- Middle road to the north-east bay and the east bay, by H-6, I-6, J-6, K-5, L-6: open on both sides of the two hills.
- Valley to the west way's end, by E-7, D-7, D-8: open, closed at its end.
- Valley to the south-east arm, by K-7, L-7, L-8: open, closed at its end.
- Valley to the south-east basin, by J-8, J-9, J-10, K-11: narrow but open.
- South-west to the basin through Aulgung Pass, by F-11, G-11, H-10, H-11, I-11, J-11: open, forks clear.
- Pass to the south hollow, by G-11, H-11, G-12, G-13: open by both ways; the boulder leaves room.
- Pass to the last way's end, by H-11, I-12, I-13, I-14: open. It ends at a wall without a reason on the map. The brief sets the maw to Konschtat Highlands there.

## Unsure

- **The maw at (1157, 1728).** The brief lists it as an exit without an id, set by hand. I took it as a warp, whose sign is not built yet (P-01), so I raised no missing name.
- **Martello markers (F001).** Three points lie on the rock. I cannot check where the towers stand in the game.
- **Drops.** The check still lists 433 drops without a line. The cartographer's handoff explains them as cliff tops, tile edges and tree crowns. I did not go through them one by one.
- **Unseen walls.** `stops.geojson` is empty here, so nothing could be checked against it.
- **Bare trees.** I judged the kind from the ticket and the faint print of the game map. I did not look at a tree in 3D.
''')
