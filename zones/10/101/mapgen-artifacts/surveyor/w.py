import json
B=["cartographer","reviewer"]
def h(i,t,b=None,f=B):
    d={"id":i,"for":f,"text":t}
    if b: d["applies_to"]={"box":b}
    return d
json.dump([
h("four-storeys","Four storeys lie over each other in the great hall: upper (+8), arena (-8), lower (-24), bottom (-40), each with its own trim of that name. Upper has three arms that end in the air over the middle (west, east, south), and two side platforms. Arena and lower have nearly the same shape: a square of 5 by 5 floor panels, a way south, a terrace; so their lines fall on each other. The levels in the data count storeys from below at each spot, so one level mixes heights: go by the height.",[168,136,344,313],None or ["cartographer","reviewer","decorator"]),
h("trap-panels","The 5 by 5 panels of the arena at -8 are trap floors (the data has 8 of them as doors). Some are missing in the walkable floor, which gives rectangles in the wall lines of the arena trim: no walls. The floor picture shows all panels; it is plain floor.",[234,194,278,238]),
h("south-passage-doors","At y 313 two openings lead from the terrace south, one above the other on three storeys. In the 3D pictures the door leaf stands in the west and the east opening at -8 and in the east one at +8; the west one at +8 has a frame and no leaf; at -24 both are wide and open to the entrance hall. The narrow opening in a frame is about x 231.7 to 236.3 and 275.7 to 280.3.",[226,308,286,318]),
h("open-ends","Two ways end in the open with no exit in the data: the south-east passage climbs stairs to +16 and stops at y 314 (x 380 to 397), and the two passages at -8 stop at x 204 and x 308. Nothing lies behind them in the 3D shapes, and the data says players do not walk there. The style guide closes such an end with a wall line (E-01).",[204,313,397,366]),
h("out-of-reach","The data calls out of reach: the upper passages with the south-west antechamber and the south-east stairs, and parts of the storeys at -8 and +8. A hint only: players may be carried there. The whole of it is shown.",[102,313,397,380]),
h("stair-walls","The wall lines have gaps along the stairs of the two long ramps (x 93 to 110 and 402 to 418, about y 184 to 304; and y 326 to 344, about x 130 to 164 and 348 to 383), and along the south-east stairs. The walls go on straight there; no tracing setting gave the missing lines.",[93,184,418,366],["cartographer"]),
h("hidden-ramp","The south-west antechamber (+8) lies over the ramp corridor (-16) at x 102 to 146, y 335 to 344, and the south-east passage (+14) over it at x 379 to 397. The upper trim leaves a strip of the corridor's roof beside them; the lower trim has the corridor whole.",[93,326,418,345]),
h("arena-roofs","In the arena trim, the corridors outside the hall and the ground between the two short passages (x 242 to 270, y 318 to 397) are roofs at about -10, not floor. Take the corridors and the entrance hall from the lower trim.",[93,250,418,397]),
h("strip-behind-walls","The bottom at -40 runs on about 4 map units behind the walls of the hall. The hall ends at its walls: x 172.6 and 339.4, y 308.4 in the south and about 142 in the north. Outside them there is nothing to walk on.",[168,136,344,313]),
h("channels","Two narrow raised channels, 1.5 yalm wide, run from the platform at -8 north, through the round opening in the relief on the north wall, and end in the open at y 115. They are real shapes and the data has floor on them. Whether players can step on them is not certain.",[243,115,269,195]),
h("relief","The big relief on the north wall (ana_relif) is marked as not floor: its ledges stand up the wall and nobody gets there. The pale shape at the middle of the wall in the upper and arena trims is its round frame, cut through.",[175,133,337,147]),
h("warp-dais","The stepped dais in the entrance hall is the mesh 'warp', 2 yalm high, with a stair on its north side: people stand on it. The floor the cover misses here is under it.",[245,360,267,389]),
h("bottom-hall","The bottom at -40 is one empty floor with 12 square piers under the arena and 4 under the terrace. The data counts it as reached, by a fall. Whether it should be drawn as floor or stay dark under the platforms is for the map's makers to choose; the trim is there because all floor must show.",[168,136,344,313]),
h("removed","There is no game map to compare with. Removed: the ceilings of hall, passages and entrance hall; in lower also the two side platforms at +8, which upper shows.",None,["reviewer"]),
],open("out/handoff.json","w"),indent=1)
open("out/report.md","w").write("""# The Shrouded Maw (10/101), surveyor, r0

There is no game map for this map and there were no remarks or findings.

## Trims

The great hall has four storeys over each other, so there are four trims.

| trim | shows | visible |
|---|---|---|
| upper | the storey at +8: antechambers, passages, terrace, three arms, side platforms; the ramps up from -24 and the entrance hall | 98.6% |
| arena | the storey at -8: the arena with its trap panels, the terrace, two short passages, the two channels | 99.9% |
| lower | the storey at -24: entrance hall, lower arena; both ramps whole | 98.7% |
| bottom | the bottom of the hall at -40 | 100% |

The cover passes: 98.8% of all floor shows.

- Each trim has one cut. `lower` also drops the two side platforms at +8, of which the cut left torn pieces.
- The relief on the north wall counts as not floor: hand-wide ledges up a wall.
- The tracing settings stay at their defaults; none of the seven tried gave the missing lines along the stairs.

## Floor no picture shows

- The floor under the dais in the entrance hall: the dais itself is the floor people stand on.
- Ledges on the relief, and strips on walls where nothing is drawn.
- A strip of 32 square map units at +7.9 over the north of the arena, with no drawn shape there.

## Unsure

- Whether players ever get to the bottom at -40, and whether it is to be drawn as floor.
- The parts the data calls out of reach: the south-west antechamber, the south-east stairs, the passages at -8. They are shown.
- Whether the two channels to the north are walked on.
""")
