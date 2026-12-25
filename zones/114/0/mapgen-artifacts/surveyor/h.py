import json
B=lambda *b:{"box":list(b)}
c=["cartographer","reviewer"]
h=[
{"id":"seven-tunnels","for":c,"text":"Seven tunnels lead from the desert to the exits, under the ground and the cliffs. Only the tunnels trim shows them, and the game map does not draw them: they are covered ways. West and north to Western Altepa Desert, east to Korroloka Tunnel, three to Quicksand Caves (north-east, middle, south) and one to the Cloister of Tremors. Boxes in map units: west 163 272 182 292, north 284 179 294 203, north-east 320 211 341 227, middle 253 259 277 272, Cloister 243 269 264 285, east 332 261 352 278, south 232 309 245 325."},
{"id":"tunnels-rest","for":c,"text":"In the tunnels trim use only the tunnels. The pieces of open desert round them, with their straight or ragged ends, are what the cut leaves over; the desert trim shows that ground whole. Wall lines there that do not follow a tunnel are of no use."},
{"id":"sunken-courts","for":c,"text":"The three built, sunken courts at the mouths of the north-east, middle and south tunnels are open to the sky and show in the desert trim, as the game map draws them. The one in the middle serves two tunnels, to Quicksand Caves and to the Cloister of Tremors. The court near 226 208 has no tunnel in the data."},
{"id":"middle-court-stub","for":c,"text":"In the tunnels trim a short built piece shows south of the middle court. The data says nobody reaches this floor, and the desert lies over it. No tunnel to an exit runs through it.","applies_to":B(248,269,252,275)},
{"id":"double-ground-east","for":c,"text":"Two pieces of terrain lie one over the other here. The lower one, up to about 7 yalms down, is in no picture: the ground above it is open desert and nothing leads in between as far as I can see. The straight lines at its edges are the ends of the terrain pieces, not walls. Draw the upper ground.","applies_to":B(320,304,328,312)},
{"id":"double-ground-northwest","for":c,"text":"As in double-ground-east: a second piece of terrain 2 to 5 yalms under the open ground, in no picture. The straight, stepped wall line here is the end of a terrain piece, not a wall. Draw the upper ground.","applies_to":B(175,191,185,201)},
{"id":"desert-larger-than-game-map","for":c,"text":"The data has walkable ground far outside the cliffs that the game map draws round the desert, on every side, to the straight ends of the terrain. Both trims leave it standing. The brief counts it as one piece with the desert; I did not find out whether players get there. The game map ends at the cliffs."},
{"id":"nothing-removed","for":["reviewer"],"text":"The desert trim removes nothing, so every shape the game map draws is in it. The tunnels trim removes ground and cliffs, all of which the desert trim shows."}]
json.dump(h,open("out/handoff.json","w"),indent=1)
open("out/report.md","w").write("""# Surveyor's report, map 114/0, Eastern Altepa Desert

## The trims

- **desert**: the open desert, both levels, with nothing removed. 99.9% of its floor shows.
- **tunnels**: the seven tunnels to the exits. They run under the ground and the cliffs, so one cut takes away everything more than 2 yalms over their floor. 99.4% of their floor shows. Pieces of low desert are left round them and mean nothing.

The cover passes. Without the second trim it passes as well, because the tunnels are under 1% of the floor, but no picture would show them.

The wall lines keep their default settings. I tried `waist_yalm` 0.6 and 2, `reach_yalm` 4 and `cliff_run_yalm` 2 on the desert: each changed the length of the lines by about 1% or less. The lines on the cliffs have gaps.

## Remarks and findings

None this round.

## Still in no picture

Two places, 320 304 to 328 312 and 175 191 to 185 201 (map units), where a second piece of terrain lies under the open ground. I left them: they look like doubled terrain, not a way or a cave.

## Unsure

- The data calls the lower ground in most of those two places reachable. I judged from pictures that it is not a way.
- Whether players can get to the wide ground outside the cliffs. The data counts it as floor, the game map leaves it out.
""")
