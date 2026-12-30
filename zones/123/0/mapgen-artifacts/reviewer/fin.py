import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="All woods that hold trees are of tree-jungle now, crowded and overlapping, with no palm, and the remarks on the two tunnel mouths, the cave and its arrow are all followed. The ways, walls and names read well. Left are blemishes: two spots where the wider new trees no longer fit, the missing shadow of F007, and a question for the editors on two tunnel ends at Gemini Falls."
d['remarks']={k:"followed" for k in ["cartographer:f10-tunnel-mouth","cartographer:k7-tunnel-mouth","cartographer:outpost-cave-full","decorator:outpost-cave-arrow","decorator:jungle-trees"]}
d['coverage']['K-6']="way to Ifrit's Cauldron dashed and clear of the wood; the side way's end at (1452, 786) may be a second exit, raised for data"
d['coverage']['L-7']="river fades east between its banks; the short way's end at (1489, 845) may be an exit, raised for data"
d['new']=[
{"role":"decorator","cell":"G-10/d3","box":[920,1278,1000,1322],"ids":["wood.maze-gap"],"severity":"low","category":"missing","title":"The wood south of the maze has no tree",
"text":"wood.maze-gap is empty in map.svg: between the maze (wall-20) and the outpost valley (wall-36) not one tree stands, though the handoff woods-tree-jungle says all 15 woods are filled. The game map draws two trees of their own there, at about (935, 1297) and (963, 1305). The new trees are about 45 px wide and high, and the strip between the two walls is about 48 px high, so compose finds no room. Right: one or two trees there, for instance as single stencils of tree-jungle in a small size, clear of both walls and of the dashed ways at x 916 and x 1005. If none fits, say so in the handoff and take the empty outline out. Also in: H-10."},
{"role":"data","cell":"K-6/d4","box":[1440,776,1500,856],"ids":["wall-108","wall-109"],"severity":"medium","category":"missing","title":"Two tunnel ends at Gemini Falls may be exits to Ifrit's Cauldron",
"text":"A question for the editors. The brief lists two more exits to Ifrit's Cauldron, set by hand and not exact, at (1464, 787) and (1495, 844), and the markers zone_4 and zone_5 stand there. The map has two short covered ways that end about 12 px and 6 px from them, at (1452, 786) and (1489, 845). Both are drawn as closed dead ends without a name. Against exits: the data has no zone line there, the two points lie just off the floor, and 3D views show plain rock at both ends, like the other dead ends of this map. If they are exits, E-01 and E-04 ask for open ends and a name; all three lie within 160 px of each other, so they would share the one label Ifrit's Cauldron (E-05). If people cannot leave there, the map is right and the two markers are wrong. Also in: L-7."}]
d['changes']=[
{"id":"F006","status":"open","why":"partly back with the wider new trees: between the Hidden Valley leader (x 735) and the covered way at x 777, and from x 710 to the leader, no tree stands any more, where the game map has the middle of this wood. The strip beside the leader is about 42 px wide and a tree about 45 px. Moving the leader's upright part, or one or two smaller single trees at about (755, 1530), would close the gap; low, as the covered ways leave little room"},
{"id":"F007","status":"open","why":"looked again at zoom 8: north of wall-46, below the terrace, the valley floor still has no shadow at the cliff's foot"}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 of Yuhtunga Jungle (123/0)

The woods are of tree-jungle now, crowded and without palms, as the ticket and the remarks ask. The lower mouths of the two short tunnels (F-10, K-7) are open, the cave at the outpost valley has full strength, and its small red arrow points west across the cliff. I looked at all 44 cells.

What is left:

- **Low, decorator:** the small wood south of the maze (G-10, H-10) holds no tree.
- **Low, decorator (F006, open again):** the middle of the wood south of Hidden Valley is bare, as the new trees are wider than the old ones.
- **Low, compose (F007):** the cliff below the terrace at Gemini Falls has no shadow at its foot.
- **For the editors:** two tunnel ends at Gemini Falls may be exits to Ifrit's Cauldron.

## Routes

- Kazham to the maze: G-5, G-6, G-7, F-7. Clear; the pale way in the west is shut by a gate and pale.
- Kazham valley to the glades and the maze's east: H-6, H-7, H-8, I-7, I-6. Clear.
- Maze to the west valley and on to F-10: F-7, E-7, E-8, E-9, E-10, F-10. Clear.
- F-10 to Hidden Valley: down the ramp and the tunnel, out through the open mouth in the cliff at (751, 1327). Clear now.
- Hidden Valley to Sea Serpent Grotto: F-11, E-11. Clear.
- Outpost valley to Hidden Valley: G-11, by the holes, the cave and the red arrow. Reads as down only.
- Maze to the outpost valley: G-10, H-10, G-11. Clear; the empty wood raised.
- Outpost valley to the two southern exits to Yhoator Jungle: H-11, H-12, I-11, I-10. Clear.
- Maze to the two northern exits to Yhoator Jungle: H-8, I-8, J-8. Clear.
- Maze to Gemini Falls: I-7, J-7. reach calls it cut off, but the dashes lead from the basin under the wall. Cleared up by the handoff way-to-gemini-falls.
- Gemini Falls to Ifrit's Cauldron: J-7, the tunnel at K-7 with its open mouth, K-6. Clear; two other tunnel ends raised as a question.

## What I am unsure of

- **The two tunnel ends.** The list of exits says one thing, the 3D views another. Somebody has to try them in the game.
- **The opening from the maze to Gemini Falls.** I did not look at it in 3D again; an earlier review saw it.
- **The three long cliffs** (ledge-19, ledge-20, ledge-21) have no red arrow, apart from the cave's. No data shows a drop there, and nobody has tried them in the game.
- **The terrace and the maze corner** nobody reaches have the floor colour on the game map. They stay pale until an editor decides, as the cartographer notes.
- **Tools' other hits.** The islands reach lists are tree trunks, holes and the outpost's platform; the loose ends are sides of ramps, basins and root bridges. I did not check each of the 430 drops without a line.
""")
