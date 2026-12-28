import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The cave map is clean: walls, chambers, dead ends and doors match the data and the game map. The open tunnel end in the northeast now runs on and fades out, both jambs show at every door that lacked one, and the tails of the red arrows start on the floor. What is left is for compose and the data: the arrows are too large for the narrow tunnels and grey the walls, and the high north has no lighter tone."
d['changes']=[
{"id":"F001","status":"open","why":"The glow still greys walls and ledges, now also wall-5 and wall-2 beside the west arrow. Since the arrows moved for F002, their shafts also cover wall corners: at about (999, 916) and (1000, 950) in the west and (1126, 945) in the east. That comes from the size of the stencil, not from the place: no place in these tunnels keeps tail, shaft and head clear of the walls. It needs a smaller arrow for narrow ways and a halo that leaves lines alone."},
{"id":"F002","status":"fixed","why":"Both tails start on the upper floor, between the walls, and both tips lie on the lower floor. The shaft over the wall corners is carried on in F001."},
{"id":"F003","status":"fixed","why":"Both jambs stand out at _1t0, _1t7, _1t8 and _1t9, and the openings measure about 6 px between them, as wide as the door. The bends of 1 to 2 px in the walls do not show as a fault."},
{"id":"F004","status":"fixed","why":"With floor-2 behind it the mouth has no darker band: the floor's tone is even across x = 1152."},
{"id":"F005","status":"open","why":"The marker is still at (1127, 678), off the floor. Nobody has answered yet; it is for the editors."},
{"id":"F006","status":"accepted","why":"The cartographer set the main floor and the highest point, and the floor still has one tone everywhere (#eac883 in the north, the middle and the west). A wall across the way to part the areas would be wrong, so there is nothing more for the cartographer to do. The fault goes on as a new finding for compose."},
{"id":"F007","status":"fixed","why":"floor-2 goes on west from the mouth for 34 px, as wide as the way and without a seam. Its walls go on, and all of it fades out. No name and no arrow."}]
d['new']=[dict(role='compose',cell='J-6/b2',box=[1140,652,1264,812],ids=['floor-1'],severity='low',category='design',title='The long climb to the north gets no change of tone',
 text="The north chambers lie at about -21 yalm and the main floor at -45.4, but the floor has one tone (#eac883) all over, also with the tone points set to -45.4 and -15, one step for each 7.6 yalm. The cartographer reports that compose gives each area between walls one tone and that the cave is one connected area. A long ramp should go from shade to shade along its length (H-02), and higher floor should be lighter (H-01). Right: the climb through J-6 gets lighter step by step, and the chambers in I-5 and I-6 are the lightest. This carries on F006. Also in: I-5, J-5, I-6.")]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Second review (r0 of this loop) of map 65/2 (Mamook)

All 19 cells were looked at again. Four findings are fixed (F002, F003, F004, F007) and one is accepted for the cartographer (F006). Nothing is left for the cartographer or the decorator.

## For the editors

- **F001, arrows (medium, compose).** The one size of the arrow is too large for tunnels about 12 px wide. The anchors I gave in F002 put the tails on the floor, but the shafts now cover some wall corners. A smaller arrow would settle both.
- **Tone (low, compose).** The north lies 24 yalm higher and has the same tone, although the tone points are set. That compose gives a connected area one tone is the cartographer's account; I saw only the result.
- **F005, marker map_d (low, data).** It stands 13 px outside the dead end at (1140, 672).

## Unsure

- Where the tunnel at (1152, 736) leads is not known, so it has no name.
- The one-way drops were judged from the heights (about 3 yalm, about 70 degrees), not tried in the game.
- Lint names ledge-3, ledge-4 and ledge-5 as loose ends: each ends in the open where a ramp runs round it. The four drops without a line are soft slopes of 1.2 yalm.
""")
