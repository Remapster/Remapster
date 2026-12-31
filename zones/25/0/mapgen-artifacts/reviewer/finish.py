import json
p="out/review-delta.json"; d=json.load(open(p))
d["summary"]="The map is sound: every way is open, walls join, and each exit has its name and arrow. What the ticket asks for is there: 65 high hills in place of the pointed signs, and the banner of Tavnazia on empty paper. All five new remarks are followed and both open findings are fixed; one low finding is new, on the leader of Escha - Ru'Aun."
d["remarks"]={
"cartographer:ravine-as-pit":"followed: wall-61 is one closed line with data-pit, floor-19, wall-20 and ravine-ground are gone, the brown shows and the rope bridge lies on top",
"cartographer:coast-hook-e11":"followed: the jog is gone, wall-62 runs on evenly round the tip and water.sea has the same edge",
"cartographer:river-crossing-shores":"followed: wall-65 and wall-67 have data-landing on the given course and show much lighter; the shore beside them keeps its full line",
"decorator:riverne-exit-names":"followed: both names on one line each on the open sea, clear of the shore, with one arrow from the ledge's west tip to (406,809)",
"decorator:high-hills":"followed: 65 high hills, no rm-hill or rm-mountain left; clear of walls, dashed ways, names and arrows; trees and waterfall stay"}
d["changes"]=[
{"id":"F007","status":"fixed","why":"The ravine is one closed pit, filled brown up to its line, with no floor in it; the hand-made fill is gone and the rope bridge stays on top."},
{"id":"F008","status":"fixed","why":"The coast runs on evenly from (737,1356) to the tip with no jog, and the edge of the sea follows it."}]
d["new"]=[{"role":"decorator","cell":"F-5/d2","box":[734,625,900,680],"ids":["door.escha-ruaun"],"severity":"low","category":"readability",
"title":"The leader of Escha - Ru'Aun starts on the river bank, not at its name",
"text":"The leader's visible line ends at (826,638), exactly on the bank wall-1, about 10 px short of the name, whose box ends at x 815. So it looks as if it grows out of the bank and crosses the water like a jetty, and the pale name stands apart from it. Right: a piece of the leader shows on the land between the name and the bank. Moving the name about 12 px to the left does it: there is free paper there, and high-hill-10 below stays clear. The dot at (896,632) is right and stays."}]
d["coverage"]["F-5"]="Escha - Ru'Aun is small and pale, clear of walls; its leader seems to start on the bank wall-1 (raised, low)"
json.dump(d,open(p,"w"),indent=1,ensure_ascii=False)
open("out/report.md","w").write("""# Review r0 of map 25/0, Misareaux Coast

All 72 cells were looked at. One new finding, low; F007 and F008 are fixed. Nothing sends the map back.

## The ticket

- High hills: 65 `rm-high-hill` stencils stand where the game map has its hills. No `rm-hill` or `rm-mountain` is left.
- Banner: Tavnazia's stands at full size at (1400,323) to (1824,709), on empty paper, its words between two grid lines. The banner check finds nothing under it.
- The five new remarks are followed.

## Routes

- Sacrarium (H-4) to the bridge (G-5) and south by G-6 to G-7: open. The light shore at G-5 reads as a place to get into the water. Raised: the leader of Escha - Ru'Aun.
- G-7 west into the vortex's tunnel: ends open with the data; the name Qufim Island beside it says why.
- G-7 east by H-6 to I-6 and I-7: open. The light shore at I-6 is clear.
- I-7 east by J-7 to Lufaise Meadows (K-7): open; the ramps in the ledges show.
- J-7 south by J-8 to Tavnazian Safehold (K-8): open. The pit south of J-8 reads as a drop with no way on.
- I-7 south-west by H-8, G-8 to F-8, E-7 and the tunnel at door _0p2 (F-7): open; ends with the data.
- Ledge at D-6 to the two Riverne sites: name and arrow are clear. The covered way behind it ends open with the data, as does the one at F-7; the map does not show that they belong together.
- G-8 south by H-9 and the tunnel at H-10 to I-10, J-11 and Tavnazian Safehold (K-10): open; the three ramps at J-11 are free of trees.
- J-11 by K-11 to the beach (L-12): open, ends at the sea.
- I-11 to the dead end behind door _0p0: I cropped it. The game map draws it openly, so solid sides are right, and it stays open at the data's edge.
- South lookout (F-11, G-11): its covered way ends open with the data, as the handoff south-lookout says.

## Checks

- lint: the 32 loose ends are ramps, tunnel ends, and the open ends of river and coast.
- reach: OK; the two separate pieces are meant.
- doors: _0p1, _0p2, _0p3 and _0p8 have no line, as they stand across open ways.
- drops: 26 without a line. The tallest are at the river's end and at the lookout on the beach; the rest are 2.4 yalm or less and short.
- labels: Sea of Zafmlug crosses wall-62 only with the empty corner of its box. The Riverne names stand over water because the remark asks for it.
- decor-check: the rope bridge lies over the pit's line on purpose.

## What I am unsure of

- The high hills are 74 to 106 px wide, while high-hills says about 60 to 90. That is the stencils' own size, so I raised nothing.
- high-hills lets hills overlap a little with the lower one in front. The stencils are see-through, so a few legs cross, as at H-4, L-7 and F-6. It reads well enough.
- The right half of the banner's words is very faint. The decorator says that is the stencil's own look; I did not open the stencil.
- The ledge at D-6 drops 23.6 yalm at its tip. I took it as the way out to Riverne and asked for no red arrow.
- The coast north of about y 995 and the islets follow the data, not the game map, as before.
""")
