import json
C=["cartographer","reviewer"]
def h(i,f,b,t): return {"id":i,"for":f,"text":t,"applies_to":{"box":b}}
H=[
h("bow-behind-rail",C,[218,82,294,138],"The bow of the bridge, north of the rail at y 134 to 138, is floor nobody reaches (heights -5.3 to -4.5). The picture shows it, and the wall lines give only the steering stand in its middle (x 244 to 268, y 108 to 138). Its outer wall is the arc under the slanted windows: take it from the texture and height maps. The dark blue panes are windows, not water."),
h("deck-stairs",C+["decorator"],[244,218,268,262],"These stairs climb north from -1.0 at y 262 to 3.1 at y 218 and lead to the Main Deck (223/0). The way is open at the top, the north end. The short lines across them in the wall preview (y 222 to 233) are steps, not walls. The strip at the top, x 244 to 268 and y 217 to 220, lies over the edge of the landing at -2.0 below: this is the only walkable floor the trim hides, and level L1 is this top step only."),
h("bridge-stairs",C+["decorator"],[230,172,282,223],"Two short flights lead down from the side rooms (-1.0) to the landing in the middle (-2.0), and one flight leads north from the landing to the bridge (about -4). They are open to walk: the wall lines at x 234 and x 278, y 200 to 223, lie on the steps of the short flights and are not walls."),
h("solid-blocks",C,[229,223,283,238],"The two pale gaps beside the deck stairs (x 230 to 243 and x 269 to 282, y 223 to 236) have no floor in the data. They are solid, not rooms the trim opened."),
h("doors",C,[205,224,307,325],"Doors stand between the side rooms and the corridor (y 235, x 208 to 227 and x 285 to 304) and before the saloon (y 314, x 246 to 266). The floor runs through them, so the ways are open. The narrow loops in the wall preview beside them are the open door leaves."),
h("boarding-doors",C+["decorator"],[161,250,351,274],"Closed double doors end the two side arms, at x 175 and x 337. Outside each is a small platform on the hull, which belongs to the Main Deck map (223/0); the brief lists no passage here, and this map's floor ends at the doors. The four dark bars outside (x 161 to 171 and x 341 to 351) are the supports under those platforms: neither floor nor wall of this map."),
h("saloon-furniture",C,[217,350,295,394],"The counters along both long walls of the saloon (x 218 to 224 and x 288 to 294, y 355 to 389) are furniture nobody walks on. The wall preview follows their front; the room's wall stands behind them, at x 218 and x 294."),
h("bridge-desks",C,[207,134,305,198],"The desks (x 220 to 226 and x 286 to 292, y 134 to 172) and the pipes and gauges (x 207 to 218 and x 294 to 305, y 173 to 198) stand on the bridge's floor before its walls. The preview follows the front of the desks; the wall is behind them, at x 218 and x 294."),
]
json.dump(H,open("out/handoff.json","w"),indent=1)
open("out/report.md","w").write("""# Surveyor's report, 223/101 (San d'Oria-Jeuno Airship), r0

This run is for a regeneration ticket: `settings.json` and `title.json` of this map changed on master. I did not touch them. The sandbox held no earlier `trim.json`, no feedback and no findings, so the trim is new.

## The trim

One trim, `cabins`, shows the whole deck of cabins below the main deck: bridge, side rooms, corridor, stairs and saloon. No room lies over another, so one trim is enough.

- `cut` above 2.0 yalms over the floor: removes the ceilings, which hid 64 % of the floor. The cut follows the floor, so it holds from the bridge (-4) up to the head of the stairs (3.1).

## Check

- Cover passes: 99.45 % of the floor shows.
- "Floor no picture shows" names one place people reach, at px (1021, 874): the edge of the landing under the top step of the stairs to the main deck. I left it, since removing the step would cut the stairs open.
- The other 27 places are floor nobody reaches. The ones I looked at are tops of walls and furniture at the edges of the rooms. The bow behind the rail also is floor nobody reaches, and the trim shows it.
- Wall lines: 15, with the default settings. They close around the rooms, except at the bow, which has no outer line. The handoff says where to take it from.
- There is no game map for this map, so nothing could be compared with one.

## Unsure

- Whether the double doors at the ends of the side arms should be drawn as ways out. The data has no exit or passage there; I passed them on as closed.
- The brief lists passages to the Main Deck at px (973, 921) and (1075, 940), 5 yalms up. I take them for the edges of the stair opening and not for ways; only the stairs lead up.
""")
