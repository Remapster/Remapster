# Rules suggested by the map check of 2026-12-29

Bev compared 100 zones and collected these. None is decided: an editor confirms, changes or drops each one. Part 1 stands in the pages of this guide as "proposed". Part 2 does not: a rule from here goes in when an editor confirms it. No role gets this file.

New since the evening of 2026-12-29: L-06, the white crystal chain, last in the first table of part 2. Its stencil and the one for bamboo (L-07) are on `master`.

## 1. In the guide as proposed

| criterion | sentence | picture | seen on |
|---|---|---|---|
| W-05 | A ledge has a gap only where the full-size height map shows a smooth slope, with no sharp edge, from its top to its foot. The walkable data does not tell: it fills narrow steep strips in, so a cliff can look walkable. | ![](pics/ledge-gap.svg) | 102, 104, 110, 118, 119, 120, 91, 83, 79 |
| W-08 | A thin wall that only the collision data has, such as along a row of plants, is drawn where people cannot walk through it, single posts not. It has floor on both sides; only ground closed in all round has none. | ![](pics/thin-walls.svg) | 291, 51 |
| E-11 | A crossing, log or bridge of the original stays only where this map's own height map shows a way over the water. | ![](pics/crossing.svg) | 82 |

## 2. Suggested, not in the guide

Their pictures are in `proposals/`, all together in `proposals/sheet-lines.png` (walls, floor, exits) and `proposals/sheet-things.png` (water, the open land, labels). When a rule goes into the guide, its picture goes into `pics/`, and `tools/style/guide.py` sets it on the sheet of its page.

| criterion | sentence | picture | seen on |
|---|---|---|---|
| W-12 | A crack that people can neither walk in nor cross, such as one with lava, is a pit too. One narrower than 12 px is drawn 12 px wide, so that the fill shows. A seam along a ledge is no crack, nor is a row of rock, which leaves the same narrow gap in the height map: the game map tells them apart. A lake of lava is no pit. | ![](proposals/crack.svg) | 265 |
| E-01 | Where the ground itself ends and neither an exit nor a passage to another map lies there, a wall line at the end of the floor closes the way. A gate that never opens, with no exit behind it, is a wall line at the gate. | ![](proposals/shut.svg) | 121, 26 |
| E-02 | Leaves and branches over a way are no roof: its sides stay solid. Only a way closed in by growth on both sides and above, as the 3D pictures show it, is a covered way (E-08). Behind an exit the short way on is drawn, never the room it leads into; for the Residential Area see E-07. | ![](proposals/leaves.svg) | 241, 233 |
| E-08 | In a jungle or forest a way closed in by growth on both sides and above is a covered way too; a narrow path under the open sky is not. Where it runs under other floor, its sides are dashed as under a bridge (F-07). An exit inside such a tunnel is shown at the tunnel's mouth: its name with a leader, and no arrow on the floor above. | ![](proposals/jungle-tunnel.svg) | 124, 236, 52/1, 141 |
| E-09 | Three more things are one-way drops and get the red arrow, in the direction people can go: a fence or rock step across a way, with a ramp up on one side and only a jump down on the other; a step of more than 1 yalm in a tunnel; and the mouth of an exit that the data marks for one direction only. Where people only arrive, no brown exit arrow stands. | ![](proposals/other-drops.svg) | 82, 5, 100, 101, 125, 148 |
| R-06 | A gold building keeps the porch or step at its entrance that the game map draws. Where a public stair between two levels of the street runs through its outline, the gold is left out on the stair. A part of the building that bridges over the stair stays gold. | ![](proposals/gold-porch.svg) | 248, 234 |
| F-03 | Floor that people can drop onto, or that has an exit or a home point, is reached: its walls have full strength. An exit still fades at its end, and tunnels keep their dashes. Land that the data gives no way to, and that the game map leaves without its floor colour, is drawn as a part nobody can reach. If only one of the two holds, an editor decides. | ![](proposals/unreached.svg) | 5, 30/1 |
| F-08 | A flight of stairs on a way that people walk, between two levels of a hall, yard or passage, is drawn, also when it lies wholly inside a building. A ramp, a door step and the stairs in a shop or another room (R-01) are not meant. | ![](proposals/hall-stairs.svg) | 243 |
| S-05 | Where the game map lets a river run on beyond the end of the data, its two banks stop apart and the water fades out between them, with no point and no line across. Where the game map closes the end of a river, ours is closed too. | ![](proposals/river-end.svg) | 262 |
| L-01 | A cliff, ridge or other landmark that runs on into rock ends as on the game map, narrowing or open. A straight line closes it only where the game map has that line. The Crags (Holla, Dem, Mea) are drawn from the front on every map, in the shape and size of the game map; the floor people walk on round them stays. | ![](proposals/into-rock.svg) | 127, 102 |
| L-07 | No tree or other stencil covers a part of a road, not even with its crown, so that the road never seems to break off. It moves to the side, no farther than it must. A bridge that carries the road is not meant. | ![](proposals/clear-road.svg) | 81 |
| N-08 | When the name of a water stands beside it and is smaller than on the game map, the side of the name that faces the water stays where the game map has it, also when it has a leader. A name that lies on the water keeps its middle. A name that a remark moved stays there. | ![](proposals/water-name.svg) | 116, 94, 238, 24 |
| N-02 | An outpost in the zone's markers has its name, also where the game map prints none. | ![](proposals/outpost.svg) | 112 |
| N-03 | A name that is too long or too tall for its place by no more than about 10 px moves by those px before it takes a smaller type. The name of a street, square, bridge or exit never takes the type of a building or a door. The name of a street or square stays inside it, turned along it where that helps, in the largest type that crosses no wall. | ![](proposals/small-move.svg) | 236, 256, 244, 87, 102 |
| N-11 | In the open, a leader that runs within about 30 px of a wall of a ruin or fort is slanted there and has no square corner, so that it does not look like one of its walls. On a City map leaders may stay straight. | ![](proposals/leader-ruins.svg) | 105, 84 |
| E-04 | An exit to another zone through a door, a gate or a boat has a label too when only the zone's list of exits has it and the data has no zone line for it. If the place in the list lies on no floor, door or boat of the map, it is left out and noted. A lift or stairs to another map of the same zone is no such exit. | ![](proposals/gate-name.svg) | 51, 52/1, 50, 260 |
| E-02 | Past an exit the sides of the short way on are solid while it lies in the open, and dashed only where rock, a building or closed growth (E-08) lies over it. Both fade out at the end as before. Ground of another map that the game map draws pale beyond the exit is not meant. | ![](proposals/dash-start.svg) | 249 (H-7) |
| F-03, F-04, F-05, H-03 | Raised ground beside the walked floor that nobody can get onto, such as the top of a cliff or a large rock, has a full outline and bare paper inside, also where the data has some ground on it. All such ground on one map looks the same. Ground that is only cut off and not raised is not meant (F-03), nor are the small rock stencils. | ![](proposals/bare-heights.svg) | 136 (J-7 has floor, the others none) |
| N-15, E-11, F-03, W-06 | A zone and its [S] zone show the rocks and far cliffs that both have alike: both maps use the shape and the line strength of the present-day map. Where their height maps differ, each map follows its own. | ![](proposals/two-eras.svg) | 137 (F-8, G-9, H-7, H-8) against 112 |
| W-05 | When an editor has tried in the game whether people can get up or down a ledge, the feedback of one map says so. That holds for the same place on the zone's other maps too. | ![](proposals/tried-ledge.svg) | 79/2 F-7 for 79/1 I-9, K-6, J-6 |
| L-01 | Things of one kind that the game map also draws in one shape, such as the pools of a hall, have one fill on a map, also those that it leaves without colour. Things that only look alike, such as a pillar and a hut, are not meant. | ![](proposals/one-fill.svg) | 149 (I-6: three pools gold, the fourth green) |
| L-07 | Where the game map draws bamboo, with its jointed stems, ours has the bamboo stencil, not palms, trees or tufts, clear of paths and walls. | ![](proposals/bamboo.svg) | 291 |
| L-06 | A long white crystal chain, a row of smooth white humps joined by low necks, such as on Qufim Island at G-6, is drawn with the `crystal-chain` stencil: one line along its middle, and a new one after a gap people can walk through. It is never one smooth outline, single crystals or a bare wall. The data tells it for sure: its meshes are called `cry_line`. A chain that is in the data is drawn also where the game map leaves it out, as in Jugner Forest at L-7. Blades that stand upright are `crystal` or `crystal-cluster`; a straight block without humps beside a Crag is a fallen piece of the Crag. A chain that begins at a Crag, as in Tahrongi Canyon at I-5, is drawn whole, and the Crag ends where it begins. A band that the game map draws wide and in one piece, as on Batallia Downs at I-10, stays a band. With floor on both sides, the cartographer draws one thin wall (W-08) exactly on the middle line, with no outline, and the links hide it; a ledge or land's edge that already runs there is that wall. In the sea and in rock there are only the links, and also where people walk under the chain, as under Drogaroga's Spine on Meriphataud Mountains from px 671 to 1226. | ![](proposals/crystal-chain.svg) | 126, 120, 119, 110, 91, 102, 104, 108, 117; alternates 41, 98, 97; bands on 105, 84, 127 |

These need a change of compose first:

| criterion | sentence | picture | needs | seen on |
|---|---|---|---|---|
| L-05 | A road, the painted pale track, is lighter than the ground beside it on low and high ground alike, so that the eye can follow it on the whole map. Where high ground is as light as the road, that whole level is toned down a little, not only a strip and not the road. | ![](proposals/road-light.svg) | compose: the height tone. Since #282 compose tones down only a strip beside the road, softly (`proposals/road-light-282.svg`), which is not what this sentence says | 108, 102 |
| E-05, E-06 | The arrow of an exit has the same colour as its label, whatever that is: on a City map red to a World or Dungeon zone, dark brown to a City, blue to the Residential Area; on every other map dark brown. | ![](proposals/arrow-colour.svg) | compose: the colour of the arrow | 230 (E-11), 236 (M-6), 245 (E-12) |
| W-10 | The open end of a landmark's long line, such as the arc of a tower or a ring that is not closed, tapers to a point over its last 28 px, as a wall's open end does. A closed ring, and an end that meets another line, stay as they are. | ![](proposals/arc-end.svg) | compose: it tapers only walls | 245 (H-3, I-2, N-5), 244 (rings round the plaza), 246 |
| R-06, W-10 | A gold block that the game map lets fade out fades out on ours too, and its outline thins to nothing with it. | ![](proposals/gold-fades.svg) | compose: a gold fill that fades | 234 (J-6 to K-8) |
| L-07, F-01 | In a jungle or wood where the game map covers the land between the ways with tree crowns, that land is filled from wall to wall with the plain colour of the crowns, and the drawn trees stay on top. This is decided once for the whole map: with pale land round groups of trees, or single trees, there is no fill. | ![](proposals/wood-fill.svg) | compose: the fill | 263 (G-6 to J-11) |

## 3. Questions for the editors (52)

Here two rules pull against each other, or none says anything.

| near | question | seen on |
|---|---|---|
| F-04 against F-06; F-03, S-02 | Say which goes first when the game map draws a room for which the data has no floor: leave it out, or draw only its pale outline as a part nobody can reach. | 233 (H-7, the pale room in the north-east) |
| F-03, F-04 | Say how ground is drawn that the game map and the 3D shapes have but the walkable data does not, where it joins ground people walk on: plain, or with the paler lines of a part nobody can reach. | 252 (E-8 to F-8, ledge north of the quay) |
| E-05, L-01 | Say whether every port names where its ferry goes. Whitegate does, by an editor's remark for that map; the ferry at 248 has no name. | 248 (H-11), 249, 53 |
| F-05, H-03 (written for World maps), F-06 | Say whether the outlines of rock heights that nobody can climb, which the game map draws round a town, are drawn (pale lines with no floor inside) or left out. | 249 (F-9, G-7, H-7, I-8, J-9), 111 (many edges) |
| E-11, F-03 | Say whether a [S] map counts as an alternate for ways behind gates that are shut in that era: leave them out, or draw them pale. | 80 (north, west and south gates) |
| S-03 | Say which colour a pool has that a channel flows through. | 26 (map 2, F-9, G-9) |
| W-11, W-12 | Say whether a wide shaft over floor of a lower map, railed or roped off, is filled as a hole, as a pit, or keeps the colour of the land. | 26 (map 1 H-8, map 2 H-9) |
| H-03, W-07 | Say how a row of steep rocks with walkable saddles is drawn, so that it still reads as a ridge and not as loose rings with short tails. | 100 (H-6, G-8, H-8, I-9) |
| N-02 | Say whether a place that teleports players to another zone, such as a swirling vortex, gets a name on the map or only its marker; and tell a vortex apart from a zone's only way in, such as the teleports to the Riverne sites. | 103 (I-9); 111 (F-11, the way to Dynamis); 126 (E-6); 24 (K-8); 25 (D-6 Riverne, F-7 Qufim Island); 52/2 (H-11); 61 (K-6); 84 (H-5, a Cavernous Maw); 33 (four teleport places and two vortices); 45 (H-12); 91 (H-6); 216 (K-7); 15 (I-14); 289 (H-11, to Misareaux Coast); 261 (G-11), 265 (H-5) and 263, arrivals of a teleport |
| E-09 | Say whether a ledge in open ground that people can walk round gets a red arrow when it is not known if they can drop down it. | 103, 102, 105, 115, 52/2 (F-6, Tandjana Islet) |
| H-03, F-05 | Say when steep mounds whose tops count as floor in the data are drawn as closed outlines. | 109 (28 mounds) |
| S-04 | Say whether a river's steep stretches between two levels, where the data has the bed as floor and no water, get the lighter shore of a crossing. | 101 (Cheval River: G-7, H-7, I-7, I-8, I-10), 81 (the same places) |
| L-01, R-01 | Say whether a small tower that people walk through, which the game map shows as an upright picture, is drawn in plan as a room or with the tower stencil. | 111 (the six Pso'Xja towers), 52/1 (J-9: both side by side) |
| W-12, S-03 | Say whether a large pit with a dry bottom that the game map fills like water is a pond or a pit. | 111 (green), 136 (brown, the same pits: J-7, H-9, G-10), 134; 130 and 289 (basins of all island groups: the data has water, the game map none) |
| F-03, W-06, H-03 | Say whether cliffs on high land outside the floor, which nobody reaches, are drawn in paler lines than the walls round the floor. | 112 (all round the field), 127 (D-6 to F-10), 126 |
| E-08, F-07 | Say what goes first where a cliff on the land above runs along a covered way, not across it: leave the cliff open there, or draw it over the dashed sides. | 112 (J-7, J-8) |
| S-03 | Say that the water of the Windurst zones, all but the Port, and of Windurst Waters [S] has the greener pond colour (Akaden, 2026-12-29, for 94), and whether that holds for the fields round Windurst too. | 116, 115, 94 |
| E-08 | Say whether a cave with chambers that the game map leaves out is a covered way too (land colour, dashed sides), or only a plain tunnel. | 126 (D-5 to F-6) |
| E-05 | Say where the arrow of an exit stands when its way ends under a landmark: on the far side in the direction one walks, or on the side of the door. | 126 (E-6, Lower Delkfutt's Tower) |
| W-12 | Say whether a ravine beside the floor that nobody can walk in counts as a pit and is filled brown. | 25 (J-9) |
| S-01, S-04, F-04 | Say whether a shallow strait between two pieces of floor, which the game map paints as floor but the data has as water, is drawn as floor or as water. | 4/2 (H-10) |
| E-05, L-08 | Say whether exits to the same zone that are more than 160 px apart may share one name in their middle, with an arrow from each, when their names would push out mountains of the game map. | 5 (H-7 to I-9) |
| L-01, L-02, E-08 | Say what goes first where a landmark of the game map lies over a covered way: its lines stay whole, or its inner lines stop short of the dashed sides. | 61 (D-7, the volcano on Vozold Island) |
| E-11, F-03 | On an alternate, say whether land that nobody can reach because its only exit is gone, with no gate or wall in between, is left out or stays with paler lines. | 88 (the foot of the gorge, C-8 to G-7) |
| S-03, F-03 | Say how water that people wade in is told from water nobody can reach, where both meet without a shore between them. | 33 (five mouths of the water round the Celestial Capital) |
| L-01, S-03 | Say which goes first for a landmark whose parts the game map tints like the water round it: that tint, or the paper colour inside. | 33 (ring and spokes of the Celestial Capital) |
| E-11, F-03 | On an alternate, say what becomes of a gorge or pit that people could enter on the original but not here, when the game map still draws it: keep it, pale lines, or leave it out. | 132 (C-5, E-8, J-6, K-6, H-10) |
| N-15 | On an alternate, say whether a name of the original stays when this zone's own game map prints no names. | 132 (The Ephemere) |
| E-11, F-02 | On an alternate, say what becomes of floor behind a gate when the data does not tell whether the gate opens there: keep it as on the original, or leave it out. | 216 (D-6 and F-11, the two lookouts); 90 (H-5, rocks that count as a door) |
| L-07 | Say whether Spalose's remark for Yuhtunga Jungle, no palms, holds for Yhoator Jungle too; the game map has palms on both. | 124 (F-7, F-8, I-8) |
| E-09 | Say whether a steep cave mouth in open ground gets a red arrow when it is not known if people can walk back in. | 124 (I-8, J-11) |
| N-01 | Say whether the lair of a zone's great monster gets a name when neither the game map nor the data prints one, and where the name comes from. | 261 (Colkhab's Hive), 265 (Achuka's Cauldron), 263 (Yumcax's Grove) |
| N-01, N-02 | Say whether the campaign fort in a [S] zone's markers gets a name on the map or stays a marker only. | 137 (H-9); 17 [S] zones have the marker |
| W-05, W-08, H-03 | Say whether a long, narrow snow bank or mound in the open, 3 to 6 yalms high with sides too steep to climb, gets a line, a closed outline or nothing; all alike on one map. | 137 (H-8 and I-8 with a line; G-8 and I-8 without) |
| E-11, F-03, F-06 | Say whether E-11 on an alternate also takes away scenery behind a closed way that nobody could reach on the original either, when the game map of the alternate still draws it. | 289 (the four spokes round the shrine) |
| E-09 | Say whether a ledge gets a one-way arrow when people can drop down it but can also walk round it on open floor. | 79/4 (H-8) |
| N-01 | Say whether a staging point gets its name when neither the game map nor the data has it. | 79/1 (K-9), 79/2 (I-9) |
| S-02 | Say from what size on an islet is drawn in full and not pale; neighbouring maps differ for the same islet. | 79/3 against 79/1, 79/2, 79/4 |
| N-15, N-01 | On an alternate, say whether a landmark's name stays when the landmark itself is gone. | 217 (G-10, Nashron's Fist) |
| E-05, N-02 | Say whether the Cavernous Maw that leads out of an Abyssea zone gets a name. | 216, 217 (F-4), 218 (K-5) |
| W-05, W-08 | Say whether a short drop at a buried ruin wall, under about 20 px long, gets a line when the game map does not show it. | 218 (ten lines) |
| dungeon page on doors | Say whether gates that stay shut until a player opens them get a small sign in a dungeon where many of them block the way. | 258 (thirteen gates) |
| W-04 | Say whether a gate that ends a tunnel for good is drawn as the thick bar of the game map or as a plain wall line. | 258 (sixteen closed ends) |
| S-03 | Say whether water in built channels that the game map paints green gets the greener colour. | 258 |
| W-01 | Say whether the outer edge of a channel nobody walks along may be thinner than the edge of the walkway. | 258 |
| E-08, W-05, E-09 | Say whether a covered way that ends in a drop has the ledge line across its mouth, or only the red arrow at an open mouth. | 267 (eleven cave mouths) |
| W-05 | Say how the steep strip beside a forest way is drawn: with a second line inside, or with one wall at its outer edge. | 288 against 121 (F-5, the same ground) |
| W-12 | An opening in a floating city or a bridge deck with only open air below keeps the colour of the land outside; brown is for shafts and pits with sides or a bottom that one can see. | 243 (Quadrangle, H-8 to H-10) |
| W-01 | A stone or brick wall round a lawn is built and straight; only the ground beside it is natural. | 80 (Westgate, Eastgate, south court) against 230, which draws the same walls straight |
| E-05, P-01 | An exit that lies under a mound in the middle of the floor gets a sign of its own instead of an arrow that points out over open ground. | 105 (seven burrows; at H-8 two arrows point at each other); 61 (H-8 and I-9, two ways to Halvung: long arrows over open floor); 84 (seven mounds; the leader in I-7 runs through a fort gate) |
| W-05, W-08 | A road in a cutting with sides too steep to walk up has its banks drawn whole on both sides, or, if an editor prefers the look of the game map, not at all; never in pieces. | 119 (the sunken road) |
| labels page, signs for warps | Show warps that are the only way between parts of a map, for instance with a soft band or a pair of signs; without them the islands read as unreachable. | 29/2 (16 islands), 29/1, 30/2 (all islands; also whether a way out by warp gets a name, E-8 and L-9) |
