import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The channels now run on beside the walkways at all 14 places, with water in all 28 strips and joined walls round them. The three passages, the two doors and every way between the halls are open, and walls, floor and water match the data and the game map. Nothing was found that a role must change."
d['remarks']={"cartographer:channels-run-on-beside-the-ways":"followed"}
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0, map 259/7 (Rala Waterways [U])

No findings. All 31 cells were looked at and compared with the heights, the texture and the game map.

**Remark channels-run-on-beside-the-ways: followed.** At all 14 places the two wall lines end 7 px before the walkway's edge and are joined by a short line across, on both sides. The colour was sampled along all 28 strips: every one is water from basin to basin. Four places (736,768; 800,960; 992,896; 928,960) and the one at 1056,1344 were also compared with the texture at zoom 16, and the strips lie on the channel ground there. The walkways kept their width.

The three changed floors (floor-2, floor-3, floor-4) are there: each passage runs on 32 px past the map's edge and fades.

## Checks

Lint, reach, doors, leaders and labels are clean (the map has no labels). Two list spots, and I raise none:

- **drops**: 22 spots of 1.0 to 3.2 yalm have no line. Those of about 3 yalm (H-9, I-8, I-9) are storage racks. The rest are low wooden platforms, barrels, crates and small clutter. The game map draws none of them, and W-05 gives a platform up to about 1.5 yalm a line only where the game map does.
- **decor-check**: the six gate bars touch the end walls of their basins on purpose (handoffs round-gates and south-gate-bars).

`stops.geojson` is empty, so it gave no drops or unseen walls to look at.

## Routes

- Passage to 259/6 (E-6) to the north-west hall: F-6, G-6. Clear.
- North-west hall to the west stone platform: F-7, F-8. A dead end, which the platform explains.
- North-west hall to the middle chamber: G-7, G-8, G-9. Clear, through door _p78.
- North-west hall to the central hall: G-7, H-7, H-8. Clear, through door _p77 and the north chamber.
- Central hall to the north-east hall: I-8, I-7, J-6, J-7. Clear; the hall is a dead end with four openings to the water.
- Middle chamber to the central hall: G-9, H-9. Clear.
- Middle chamber to the passage to 259/2: G-9, F-9, F-10, E-10. Clear.
- Central hall to the passage to 259/3: I-9, I-10, H-10, H-11. Clear, over the south stone platform.

Cleared up on the way: small dark ticks on the walkway walls in the middle of the strips, seen at zoom 1 and 5. At zoom 16 the walls have an even width there.

## What I am unsure of

- The central and north-east halls lie 4 to 5 yalm below the walkways, but their floor hardly differs in tone, so the ramps do not read as ramps. That follows from mapgen's own setting: one step of tone takes 15 yalm, and none of the three heights is set. An editor may want it otherwise.
- The game map draws each round gate as one bar across the way. Here it is two bars beside an open way, because a passage has to be open (E-01).
- The game map leaves the strips beside the walkways dry. They have water here because the remark asks for it.
""")
