import json
d={"format":"remapster-review-delta/1",
"summary":"The drawing is right: the four closed ways end at a wall with nothing behind them, and the shut buildings keep their gold shapes without names. Two names have come over from the original that do not belong here: Dynamis - Windurst and Dynamis - Windurst [D] mark ways into Dynamis from Windurst Walls, but this map is Dynamis - Windurst itself. Its one exit in the brief, to Windurst Walls, has no name.",
"remarks":{},
"coverage":{
"S1":"wall-105 closes the hillside at the shut stone door and the covered way behind is left out; the gold house is whole and has no name.",
"S2":"Gold manor whole, no name or leader left. The 4 px way that reach names at (661, 582) is the narrow strip behind it, drawn as in the original.",
"S3":"Plain gold, no name, as heavens-tower-no-name asks.",
"S4":"Gold manor whole, no name or leader left.",
"S5":"Both gold buildings whole, porch kept, no names or leaders left.",
"S6":"wall-101 joins both side walls and closes the west road; nothing behind it.",
"S7":"Gold manor whole, no name or leader left.",
"S8":"wall-tbc5ee closes the archway, nothing behind it; the steps in front stay. The name for the exit here is raised: dynamis-windurst.",
"S9":"wall-103 joins both side walls and closes the south road; only the title banner lies south of it.",
"whole":"Land, water, bridges and gold shapes are as in the original; game map, texture and floor show no further difference. The names dynamis-windurst (C-12) and dynamis-windurst-d (I-7) are the original's and wrong here: both raised. No exit arrows on this map. North Auction House keeps its name and leader, which crosses two lines as in the original."},
"new":[
{"role":"decorator","cell":"C-12","box":[336,1528,547,1556],"ids":["dynamis-windurst"],"severity":"medium","category":"wrong",
"title":"The exit to Windurst Walls is named Dynamis - Windurst",
"text":"The label dynamis-windurst came over from the original, where it marks the way into Dynamis (N-02). This map is Dynamis - Windurst itself, as its title says, so the name sends a player to where they already are. The brief's table of exits has one exit here: Windurst Walls (239), at about (300, 1680), B-13, set by hand and not exact. Right: take this label out and give that exit the name Windurst Walls, type door, small and pale as N-02 asks, with the brief as its source in the note. Place it by that point: within about 40 px it needs no leader, farther off it does (N-10). It gets no exit arrow, and the wall wall-tbc5ee stays closed."},
{"role":"decorator","cell":"I-7","box":[1068,900,1208,955],"ids":["dynamis-windurst-d"],"severity":"medium","category":"wrong",
"title":"Dynamis - Windurst [D] is named, but there is no way to it here",
"text":"The label dynamis-windurst-d came over from the original, where it marks the way into Dynamis - Windurst [D] from Windurst Walls. Its note cites the brief's table of exits, but the table of this map has no such exit, only Windurst Walls at B-13, and features.geojson has no marker for it at the tower. The name promises a way that the data does not have. Right: take the label out, and put nothing in its place. It is also the label that svgq labels reports as lying over water and 44 px from its place without a leader; both go with it."}],
"changes":[]}
json.dump(d,open('out/review-delta.json','w'),indent=1)
r=open('out/report.md').read()
a=r.index('## Routes'); b=r.index('## Cleared up'); 
routes=r[a:b].replace("The map has no exits, so I started on the south shore. I walked it on the finished picture at zoom 2.","No way is drawn open to another zone, so I started on the south shore. I walked it again on the finished picture at zoom 2.").replace("The way ends at a wall across the archway. Nothing raised.","The way ends at a wall across the archway. Raised: the name above the yard is this map's own, and the exit to Windurst Walls there has none.").replace("as the remark asks. Nothing raised.","as the remark asks. Raised: Dynamis - Windurst [D] beside the ring, a way this map does not have.")
rest=r[b:].replace("## Cleared up since the last review","## Cleared up in the review of 2026-12-31")
i=rest.index("- **Checks.**")
rest=rest[:i]+"""- **Where the way out is.** The brief has the exit to Windurst Walls at (300, 1680), set by hand and not exact. I asked for its name there. Nothing else in the files confirms the place.
- **Checks.** `lint`, `doors`, `leaders` and `decor-check` show nothing to raise. `labels` flags only Dynamis - Windurst [D], which is raised. `reach` names one narrow strip behind the manor at E-5, drawn as in the original. `drops` lists 37 beside walked floor that the original's list lacks. The tall one, at (958, 464), lies over the left-out passage; the others are 1.6 yalms or less, and I did not look at each.
"""
open('out/report.md','w').write("""# Review r0 of 187/0, Dynamis - Windurst

Two findings, both medium and for the decorator. Two names came over from the original that are wrong on this map:

- **Dynamis - Windurst (C-12)** is this map's own name. The exit the brief has there leads to Windurst Walls, so that is the name it should have.
- **Dynamis - Windurst [D] (I-7)** marks a way that the brief does not have here. It should go.

The drawing itself is right, and Heavens Tower stays without its name.

"""+routes+rest)
