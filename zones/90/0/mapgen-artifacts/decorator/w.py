import json
H=[
("outpost-name-removed",["reviewer"],"The label Outpost of the original is taken out, with its leader and the fill of its house. The guard house is gone (table row 5), nobody can enter the new tower (N-15), and this zone's game map does not print the name.",{"box":[1390,710,1424,745]}),
("tower-k6-fill",["reviewer"],"outpost.tower is the paper fill and outline of the new broad tower, on the cartographer's wall-11. decor-check names it for that reason. It is meant.",{"feature":"outpost.tower"}),
("gates-drawn",["reviewer"],"The four gates are landmarks: two paper blocks each, with the way open at the door. The game map draws none; they are new in the data and stand across the ways to the exits. They lie over the walls on purpose, as the gates run on over the banks, so decor-check names them. The gap is drawn 6 px wide, a little wider than the door (4 px), so that it stays open between the outlines. The round towers beside the gates at I-11 and L-11 are left out as small.",{"box":[820,532,1480,1448]}),
("hut-f5",["reviewer","cartographer"],"New in the game at F-5 (table row 9): a round-backed hut of hide at the south bank of the way to Hoaxmarsh, with short spiked fences before it. The hut is drawn as a landmark over wall-3; the fences are left out as small. Whether people can enter it was not checked; it is drawn closed.",{"box":[704,686,728,706]}),
("boulders-not-seen",["reviewer","cartographer"],"Two small boulders mark door _2i4 on the way to the north area, on the word of boulders-h5. The views I made from 980,658, 990,657, 1012,650 and from above show no boulders there, so their number and shape are a sign, not a trace. When they open is not known.",{"box":[990,645,1006,670]}),
("north-road",["reviewer"],"road.north-round follows the road the texture shows in the new north area, in the width of the other roads here. The game map does not draw this area at all.",{"box":[1060,518,1145,602]}),
("grauberg-arrows",["reviewer"],"The two ways to Grauberg [S] bend west and east past the zone line, while the exits lead south. Each arrow points south from under the end of its drawn road; for that the label anchors stand 25 and 26 px beside the zone lines. The exits are more than 160 px apart, so each has its own name (E-05).",{"box":[804,1440,1128,1660]}),
("small-new-things-left-out",["reviewer"],"Table rows 6 to 8 and 10 to 17: the palisade at E-12 is the cartographer's wall-10, the gate at K-4 is drawn. The rest are towers about 8 px wide on the banks, posts and fences: too small to help, and not on the game map.",{"box":[560,600,1560,1610]}),
("exit-e12-gone",["reviewer"],"The game map still draws the way at E-12 on past the palisade. It is closed here (E-11), so there is no name, arrow or road behind it.",{"box":[576,1484,640,1612]}),
]
json.dump([{"id":i,"for":f,"text":t,"applies_to":a} for i,f,t,a in H],open('out/handoff.json','w'),indent=1)
json.dump([],open('out/replies.json','w'))
open('out/report.md','w').write("""# Pashhow Marshlands [S], 90/0, round r0: decorator

There were no remarks and no findings. The map is an alternate of 109/0, so only the listed changes and the exits were touched.

## Changed
- Outpost (K-6): the fill of the old guard house and the label Outpost with its leader are gone. The new broad tower has a paper fill and an outline.
- Four gates drawn as landmarks, open at their doors: K-4, F-11, I-11, L-11.
- North area (H-4, H-5): its road is drawn from the texture, and two boulders mark door _2i4.
- F-5: the new hut on the way to Hoaxmarsh is drawn.
- Exits: the arrows start at the ends of the drawn roads. The two Grauberg [S] names stand side by side; Rolanberry Fields [S] starts where the game map prints it; Beadeaux [S] is clear of the grid line.
- The ponds, the older roads and the five marsh names are as in the original.

## Unsure
- Outpost: the name is taken out because the house is gone and this game map does not print it. An editor may want it for the new tower.
- Boulders: I did not see them in the views; the mark rests on the cartographer's handoff.
- Gates and hut are not on the game map. They are drawn because they are new here and help people find the way.
- Whether people can enter the hut was not checked.

## Checks
- `svgq.py labels`: all 9 labels clear.
- `svgq.py decor-check` names the gates, the hut and the tower, because they lie on walls. That is meant.
""")
