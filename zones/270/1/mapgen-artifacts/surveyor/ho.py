import json
C=["cartographer","reviewer"]
L=[]
def a(i,f,t,b=None):
    d={"id":i,"for":f,"text":t}
    if b: d["applies_to"]={"box":b}
    L.append(d)
a("one-trim",C,"One trim, caves, shows the whole map. No walkable floor lies over other floor, so the map needs no bridge, no floor-L1 bar and no walls-hidden line. The upper-level pieces in brief.md are hanging roots and the outer side of the tunnel ceilings; the nine marked 'crosses the floor' (P4 to P11 and P14) are such ceilings, 5 to 6 yalms over the tunnel floor. Do not draw them.")
a("climb-woh-gates",C+["decorator"],"A cliff across the tunnel: floor at -30 south of it, at -20 north of it. A root hangs down it and the data has a climbing marker there, so people climb it. The floor north of the cliff, up to the zone line at (135, 102), is part of the map although the data calls it unreached. Draw the ledge, and go on to the exit.",[146,120,156,136])
a("climb-dho-gates",C+["decorator"],"A cliff across the tunnel with a climbing marker: floor at -30 west of x 135, at -20 east of it. The way goes on east and south, down to -30 at the zone line (151, 440). The floor between is part of the map although the data calls it unreached.",[130,410,140,422])
a("climbs-middle",C+["decorator"],"Three more cliffs of 10 yalms across tunnels, each with a climbing marker: at (249, 247) -20 west and -10 east (the ledge runs along x 247); at (270, 295) -20 west and -10 east (the ledge runs along x 263); at (273, 304) -10 north and -20 south (the ledge runs along y 304).",[245,235,285,306])
a("cave-under-climb",C,"The dead end west of the cliff at x 263 has its floor at -21. The data finds no path to it, but the climbing marker at (270, 295) is by its cliff and the game map draws it. Draw it as normal floor, not with the paler lines of a place nobody reaches.",[245,282,264,294])
a("no-lines-on-ways",["cartographer"],"The traced wall lines stop where the data's reached floor stops. The ways to Woh Gates (north of y 128), Dho Gates (east of x 135), Moh Gates, Sih Gates and Yorcia Weald (east of the river), the dead end at (254, 288) and the river have no lines. The picture shows their floor and edges: take the walls from there.")
a("river",C+["decorator"],"An underground river crosses the tunnel from north-west to south-east. The data has no water surface: the picture shows its bare dark bed, at about -19, between banks at -10. It goes on into the rock at both ends. The game map draws it as one shape with the tunnel. The watercraft marker lies on it and the way to Yorcia Weald goes on from its east bank at (299, 224). Draw it as water with banks on both sides; the strands over it are roots, no bridge.",[287,212,304,236])
a("root-nest",C+["decorator"],"The dead end holds a nest of woven roots on a flat grey-green slab at -10. The slab is floor, so the other colour is no water and no gap.",[161,282,173,294])
a("rieve-lines",C,"The line the game map draws across the tunnel at (279, 233) is at the place of a barrier in the data (_pis, _pit), a colonization rieve by its size, and not a drop: the floor is at -10 on both sides. Leave the way open.",[275,229,284,237])
a("ceiling-scraps",["cartographer"],"At some bends a strip of ceiling, up to 2 map units wide, still lies along the wall and shows darker. The floor runs on under it to the wall. In the ways past the exits the edge also has small notches where two cuts meet, as at (143, 96), (400, 430) and (406, 442): draw the wall straight through.")
a("not-on-game-map",C,"The game map leaves out whole parts that the data has as reached floor: the chamber and loop at (165 to 200, 77 to 112), the cave in the far west (72 to 102, 242 to 272), the ring of four caves in the south-east (408 to 454, 384 to 430) and the chamber and loop in the south (215 to 249, 462 to 498). They are in the trim and are floor. The game map also sits off the data by some units, not by one shift: take only shapes from it.")
a("removed",["reviewer"],"The trim removes rock ceiling, hanging roots and vines only. No shape the game map draws is removed.")
json.dump(L,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Survey of 270/1, Cirdas Caverns (r0)

## The trim

One trim, `caves`: every tunnel and chamber with the rock ceiling taken off. No walkable floor lies over other floor, so one is enough.

- A general cut, 3 yalms over the floor, takes off ceiling, roots and vines. It is in 8 boxes only so that it leaves out the ways to Woh Gates, Dho Gates, Moh Gates and Yorcia Weald. The data calls the floor there unreached, so the general cut took it away with the ceiling.
- Fixed cuts follow the slope of those four ways, and of the way down to Sih Gates.
- One fixed cut opens the dead end at (254, 288), which the general cut left closed.
- Nine `notfloor` boxes: the outer side of tunnel ceilings, which the data takes for bridges.

## Checks

- Cover passes: 99.0 % of the target, 98.2 % of all reached floor. "Floor no picture shows" is empty.
- Wall lines previewed with the default settings: 73 lines, clean along the tunnels. No tracing setting changed.
- Looked at: the whole map beside the game map, each way past an exit, the river, the dead end and samples of the bends.

## Feedback and findings

None in this round.

## Unsure

- That people climb the cliffs rests on the climbing markers and a hanging root at the first one, not on the data's paths (handoff `climb-woh-gates`, `climb-dho-gates`, `climbs-middle`, `cave-under-climb`).
- The river has no water in the data. That it is water rests on its bed, the watercraft marker and the game map (`river`).
- The line on the game map at (279, 233) is read as a rieve (`rieve-lines`).
- Four parts of the map are not on the game map (`not-on-game-map`). They are kept, since the data has them as reached floor.
- The whole-floor share is close to the limit of 98 %. What is missing is roots and ceiling that the data counts as floor, and thin strips of floor at the bends.
""")
