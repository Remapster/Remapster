import json
C=["cartographer","reviewer"]
h=[
{"id":"hall-gap","for":C,"applies_to":{"box":[241.5,241.5,270.5,270.5]},"text":"The round hall is a well. At height 0 stand five wing balconies' worth of ledges, a bridge from the north (u 254 to 258) and a ring round the lift. Between them nothing is drawn, so the hall pictures show the shaft floor 16 yalms below. The walkable data still has floor at -0.6 to -0.8 all across this gap, on a surface that is not drawn. The game's map draws one plain disc. It is not known whether people can cross the gap in play."},
{"id":"hall-rim","for":C,"applies_to":{"box":[241.5,241.5,270.5,270.5]},"text":"The hall's rim is traced from the shaft wall at -16 (city_deepest_line_yalm 20), as one near-closed circle that also runs under the ledges and across the mouths of the wings. It fits the circle on the game's map. Leave the wing mouths open where the floor goes through."},
{"id":"lift-hole","for":C,"applies_to":{"box":[251,251,261,261]},"text":"The white hole in the middle of both layers is the lift @090 to map 9/0. The platform is not in the drawn geometry, so no trim can show it. It is a lift, not a wall or a pit."},
{"id":"passage-walls","for":["cartographer"],"applies_to":{"box":[304,207,356,228]},"text":"The passage to Beaucedine climbs from 0 to 16. The tracer gives no wall lines for u 307 to 332 and 338 to 349, nor for most of the leg that turns north at u 349 to 355, and no setting tried brought them. Both sides are walled: take them from the floor's edge (v 221 and 227, then u 349 and 355). The floor's straight end at v 208 is the way out."},
{"id":"passage-turn","for":C,"applies_to":{"box":[340,205,356,228]},"text":"The data has the passage turning north at u 349 to 355; the game's map fades it out straight to the east instead. The trim keeps the turn, since it is walkable floor."},
{"id":"shaft-layer","for":C,"applies_to":{"box":[241.5,241.5,270.5,270.5]},"text":"The shaft layer is the round floor at -16 right under the hall. The game's map of this place does not draw it apart, and the floor goes on into map 9/0. It is a layer because it is walkable floor under other floor."},
{"id":"nothing-removed","for":["reviewer"],"text":"The trim removes no shape that the game's map draws: only ceilings, the dome with its beams, and walls more than 3 yalms over the floor."}]
h[0]["text"]=h[0]["text"].replace("five wing balconies' worth of ledges","ledges at the mouths of the wings")
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/notes.md','w').write("""# Pso'Xja 9/1, survey notes, round 1

## Layers
- **hall**: the entry floor at height 0 (round hall, four wings of rooms) and the passage climbing to 16 towards Beaucedine. One cut, 3 yalms over the floor, takes the ceilings and the dome. Wall mouldings, lamp stands, ceiling slabs and dome beams are marked as no floor; without that they lift the cut and stay standing.
- **shaft**: the round floor at -16 under the hall, by the lift to map 9/0. It lies under the hall floor, so it needs its own layer. One cut at the fixed height -12.5.

## Checks
- Cover passes: hall 99.8%, shaft 100%, whole floor 99.8%. What is still hidden is mostly strips along the walls of the climbing passage.
- hall traces walls down to 20 yalms (default 8): that closes the hall's rim, 72 lines to 67, 14 fewer loose ends. The other settings tried added clutter or changed nothing.
- Eight more operations for the mouldings of the climbing passage raised the cover to 99.96% but moved no wall line, so they were left out.

## Notes and findings
None this round.

## Unsure
- The gap in the hall: the data has walkable floor at -0.6 to -0.8 where nothing is drawn. It is kept as floor. If nobody can walk there in play, it should be marked as no floor.
- Whether the shaft floor belongs on this map or only on 9/0.
- The passage's last leg goes north in the data and fades out to the east on the game's map.
- The climbing passage has no traced walls for much of its length.
""")
