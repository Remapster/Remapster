import json
OUT = "out/"
W = {
 "F001": "all four pools have a closed wall line with the floor cut out, and the way past each is open; they look like those on 63/4 and 63/2",
 "F002": "all four pools are ochre up to their lines, in the same tone as on 63/2 and 63/4",
 "F003": "all seven pools have their wall lines, the ring its rock, and the way between the two at the hall's mouth is open",
 "F004": "all seven pools are ochre up to their lines and the rock in the ring is free",
 "F005": "all seven pools have a closed wall line, and the ways past them are open, also between the two at the tunnel's mouth",
 "F006": "all seven pools are ochre up to their lines, with the rocks in the three rings left free",
 "F007": "all five pools have a closed wall line and the way past each is open; they match the pools on 63/4 and 63/8",
 "F008": "all five pools are ochre up to their lines",
 "F009": "the nine pools are no longer brown, and only the gorges are",
 "F010": "the nine pools are ochre up to their lines, as on 63/2 and 63/10; nothing is in the gorges",
 "F011": "both pools are no longer brown, and only the gorge is",
 "F012": "both pools are ochre up to their lines, as on 63/4",
 "F013": "both pools are no longer brown, and only the gorge is",
 "F014": "both pools are ochre up to their lines, as on 63/4 and 63/10",
 "F015": "both pools are no longer brown, and only the gorge is",
 "F016": "both pools are ochre up to their lines and look like the same pairs on 63/6",
 "F017": "all eleven pools are ochre up to their lines and look like those on 63/2 and 63/10",
 "F018": "the six small pools have a wall line and the thin edges are gone",
 "F019": "all 19 pools have a wall line with the ochre inside, as on 63/2; no way is closed by them",
 "F020": "both rocks stand free in the lava with an outline. It is thinner than on 63/2, but it matches the shore of this hall, which nobody can reach",
 "F021": "all four passages have solid sides that fade out, as on 63/2 and 63/3",
 "F022": "all seven passages have solid sides that fade out, as on 63/3, 63/5, 63/8 and 63/9",
 "F023": "all six passages have solid sides that fade out, as on 63/4, 63/5 and 63/8",
}
new = [{
 "map": "63/6", "role": "cartographer", "cell": "G-9", "box": [842, 1163, 1301, 1247],
 "ids": ["wall-36", "wall-37", "wall-38"], "severity": "low", "category": "design",
 "title": "The rocks in three ring pools have no outline",
 "text": "The rocks in the middle of the ring pools wall-36, wall-37 and wall-38 are only light spots in the lava, at (852, 1203), (909, 1236) and (1293, 1172). The same rock has an outline on the other maps, such as wall-12, wall-13 and wall-14 on 63/2 and wall-7 on 63/5. Give each rock a small closed rm-s-wall along the inner edge of the lava (lava-pit-10, lava-pit-11 and lava-pit-14), without data-pit or data-hole. Also in: G-10, J-9."}]
s = ("The ten maps now look as if one hand drew them: every lava pool has a wall line and ochre lava, the deep gorges are brown on all maps, and all passage sides are solid. "
     "All 23 passages still lie where the other map has them and are open on both sides. One low finding is left: three rocks without an outline on 63/6.")
json.dump({"format": "remapster-review-delta/1", "summary": s, "new": new,
           "changes": [{"id": k, "status": "fixed", "why": v} for k, v in W.items()]},
          open(OUT + "review-delta.json", "w"), indent=1)
open(OUT + "report.md", "w").write("# Zone review r1, Lebros Cavern (63)\n\n" + s + """

## What I am unsure of

- **The look of lava.** Ochre with a wall line is my choice, after 63/2 and 63/4. The style guide only says that lava stays ochre. An editor may want to confirm it.
- **The gorges** are brown, though lava lies at their bottom too, 27 yalms and more down. The lava halls on 63/2 and 63/4 are ochre, as the game map tints them.
- **The small pools** are drawn on all maps now, though the game map leaves out nearly all of them.
- **Walking over the pools.** `walkable.geojson` counts a flat sheet in the pools as floor, and the cartographer of 63/9 passes on a note that people can walk over them. In the height map it lies about 3 yalms below the ground round it, so I took it for the lava. Nobody tested it in the game. If people can walk there, the pools need a thin edge instead of a wall line.
- **The lava hall on 63/4** has thinner outlines than the one on 63/2. I let it stand, as nobody can reach those shores.

Looked at: the nine changed maps at zoom 2, not cell by cell; 63/2 did not change. The passages were compared by the positions of their strips and by eye.
""")
print(len(W), len(new))
