import json, os
r=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","out")
p=os.path.join(r,"review-delta.json"); d=json.load(open(p))
d["coverage"]["K-11"]="ledge-6 is right: the platform's built front, 7 yalms high in the middle, with a rock ramp up on each side; its ends lie where the drop falls to about 1.5 yalm and stay open. ledge-1, ledge-2, pools and doorway _1qp right"
d["summary"]=("The map keeps all it had and now shows the three steps in the tunnels at H-7, K-6 and G-9, each with a ledge from wall to wall and a small red arrow. "
 "The platform front in the end hall is new and matches the heights and the 3D view. Every way can be followed; only the small tone patches of F009, for compose, are left.")
d["remarks"]={"cartographer:tunnel-steps":"followed","decorator:tunnel-step-arrows":"followed"}
d["new"]=[]
d["changes"]=[{"id":"F009","status":"open","why":"still there: the darker patch with a hard edge at the pit in K-9/a2 and the small pale wedge in F-7/a1 at about (710,861)"}]
json.dump(d,open(p,"w"),indent=1)
open(os.path.join(r,"report.md"),"w").write("""# Review r0 of map 62/2 (Halvung), regeneration ticket #531

All 37 drawn cells looked at. Nothing new to raise. F009 (small tone patches with hard edges, K-9 and F-7, for compose) stays open; it is low and goes to the editors.

## The two changed remarks

- **tunnel-steps**: followed. ledge-3 (H-7), ledge-4 (K-6) and ledge-5 (G-9) run from wall to wall on the given points. The heights show a steep break at each, and `stops.geojson` has a drop of 4.5 to 4.7 yalms there with no way back.
- **tunnel-step-arrows**: followed. Each arrow crosses its ledge and points down the drop: east, east, south. They are K 0.36 and up to 3 px off the given spots, so that their tails keep clear of the walls. I agree with that.

## New without a remark

- **ledge-6 (K-11)**, the platform front in the end hall, replaces the decorator's barrier. It is right: at x 1376 the floor rises from 16.9 to 23.9 yalms in one step, and the 3D view shows a built wall. Beside it the rock ramps climb from about 17.5 to 22 yalms, so its open ends are right too.

## Routes

- Exit z1qk (E-7) to exit z1qi (F-7), by E-6, F-6 and the bridge at y 800: clear. Cut off from the rest, as the handoff upper-way-apart says.
- Exit z1qm (D-9) by E-9, E-8, F-8 to the hall in G-7 and G-8: clear. Branch from E-9 to the passage in F-10: clear.
- Lower cave in E-7 over the bridge at y 928 to the hall, by F-7: clear.
- Hall by H-7 to the hall in H-6: the new step reads as one way, east. Doorway _1qc is open.
- H-6 by I-6, J-6 to the passage in K-6: the new step reads as one way, east.
- J-6 by I-7 to both bridges of the east canyon (H-8, J-8): clear.
- Hall in G-8 by G-9 to H-9 and H-8: the new step reads as one way, south.
- North walkway (H-8) by the sloping way (I-8) to J-8, J-9 and the passages in L-9 and I-10: clear.
- South walkway (J-8) by the low tunnel to the low chamber (J-9): clear, dashed under the corridors.
- J-9 by the causeway (K-9, K-10) to the end hall and its platform (K-11): clear; the way up beside ledge-6 can be seen.

## What I am unsure of

- **The three steps were not walked on this map.** The remark says so too. The data agrees with it, but only a try in the game settles it.
- **Exit z1qm (D-9).** The drawn road turns north past the exit and the arrow points north, as in the data. The game map fades the road out before the turn, and its arrow points west. I let it stand, as the arrow starts where the drawn road ends. An editor may want the game map's version.
- **Exit z1qi (F-7).** Its arrow starts at the end of the drawn road and points north to the name, while the road itself runs east there. The wall of the hall leaves little room for an arrow to the east. I let it stand.
- **Passages to 62/1 (F-10, K-6, I-10, L-9).** The brief marks all four "people only leave here", set by hand. I took that as a mark of the map link, not as a one-way mouth that needs a red arrow (E-09).
- **Pillars in the end hall (K-11).** The four north of the platform are drawn, the two like them on the platform, at about (1366,1446) and (1386,1446), are not. The game map leaves the hall out and no rule asks for them.
- **Door _1q9 (L-9).** It stands on the edge to 62/1; I see only this map, so I cannot tell whether 62/1 draws the same doorway.

## Tool lines that are no findings

- reach: z1qk and the low chamber are cut off as their handoffs say.
- lint: the two loose ends are those of ledge-6, open on purpose; the two slivers at the pools in H-9 do not show on the finished map.
- doors: the seven without a line are 1.4 yalm wide and stand free inside chambers, no doorways.
- drops: the tall ones without a line that I followed up are pillars and things standing on the floor, or the low chamber under the corridor.
""")
