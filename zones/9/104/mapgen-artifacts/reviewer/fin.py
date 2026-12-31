import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="A small, clean map: every way is open from the round room by the lift hall to the platform and down to the rubble, and both labels are clear. Walls, platform, stairs and rubble agree with the heights and the texture. One blemish: the shrine in the round room is one lopsided outline round two different things."
d['coverage'].update({
"F-8":"round room closed but for its corridor, piers as in the data; shrine and floor opening share one outline (raised, low); the 1.9 yalm drop found at 746,1020 is inside the dome, no way",
"I-7":"room, platform and its stairs as in the data; the two free ends at 1146,915 and 1158,915 are right, the drop beside the stairs runs out there; name small and without arrow (N-02)",
"H-9":"rubble line closes the corridor, floor behind it pale and closed; the three drops found at x 1018 to 1036 are the fallen blocks themselves",
"I-9":"both flights lie where the heights step down (-48.1 to -51.6 to -55.8), corner rounded as the wall is, nothing across the way"})
d['new']=[{"role":"cartographer","cell":"F-8/b3","box":[732,1005,760,1043],"ids":["wall-t3e60f"],"severity":"low","category":"readability",
"title":"The shrine and the opening in the floor beside it read as one odd shape",
"text":"wall-t3e60f runs in one line round two things: the raised half dome east of x 743 (4 yalm high) and the half-round opening in the floor west of it (x 732 to 743, y 1014 to 1034). Seen from above in 3D they meet along a straight edge at x 743. On the map a player sees one lopsided block and cannot tell the raised part from the opening. Right: keep the outline as it is, and add the edge between the two, a built line from (743,1014) to (743,1034) that ends on the outline at both ends, so that the opening has a closed line of its own (W-12). Leave it without fill and without a hole or pit mark until an editor says what one sees there, as shrine-half asks."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of map 9/104 (Pso'Xja)

One new finding, low: the shrine in the round room (F-8). Nothing else to change.

## Routes

- Lift (H-8) to the round room (F-8), by G-8: open all the way, also at door _i95. The shrine stands free and people walk round it; its shape is raised.
- Lift (H-8) to the platform with Beaucedine Glacier (I-7), by I-8: open; the stairs show the way up, the line round the platform shows the drop.
- Lift (H-8) to the rubble (H-9), by I-8 and I-9: open down both flights; the line and the boulder say why the way ends. Behind them the walls are pale and closed.
- Round room (F-8) to the platform (I-7), through the lift hall: open, nothing across.

There is no game map for this map, so the landmarks were held against the texture, the heights and 3D views only.

## Unsure

- The shrine: the data has only half a dome, with treads of a spiral stair inside, and an opening with nothing under it, also with the whole zone shown. An editor should say what stands there in the game and whether a way leads down.
- Beaucedine Glacier: small and without an arrow is right if people are carried from the platform. That comes from the data, not from a test in the game.
- The rubble: in 3D there is a dark gap over the blocks. That nobody gets past them comes from the simulated walker.
- Gate _i9h of the lift is not drawn. Its way is open, and the handoff lift-door names it for a marker.
- The south corridor is 8 yalm lower than the hall and has the same tone. With the heights in use one step of tone is 15 yalm, and H-01 lets a map with little height hardly change colour, so this is no finding.
""")
