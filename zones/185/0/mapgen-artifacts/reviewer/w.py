import json
same="Loose ends, drops and leaders the tools list are as in the original."
cov={
"S1":"Manor interior gone, wall-17 closes the porch at the shut door; forecourt, steps and name stay. Clean.",
"S2":"Both house rooms gone, the street wall runs straight past both doors; the gone ground at D-6 is only a strip at the house front. Clean.",
"S3":"Three house rooms gone, the wall runs on behind the walkway without a gap. Clean.",
"S4":"Tavern gone, wall-45 closes the balcony's back and meets both ends; label and leader gone too. Clean.",
"S5":"Residential exit closed by wall-t223bb across the whole opening, strip and label gone. Clean.",
"S6":"Guild and sundries rooms gone, walls closed. The stairwell stays and is right; the edge of its upper landing over the lower hall has no line (raised, low).",
"S7":"Grocery and the two rooms south gone, walls run through; stairs and the dashed line under the walkway stay. Clean.",
"S8":"wall-53 closes the north way over its full width. The way behind stays pale, but its solid sides are paler than the dashes (raised, low, compose).",
"S9":"Both shops gone with labels and leaders, wall closed behind the walkway. The new ground at K-7 is a strip at the house front, too small to draw.",
"S10":"The room at M-8 is gone, wall-5 runs through to the walkway's end. Clean.",
"S11":"Three rooms gone, one straight wall behind the walkway, stairs kept. Clean.",
"S12":"wall-47 closes Westgate's way from side to side. Sides behind it: see the low finding for compose.",
"S13":"wall-50 closes Eastgate's way from side to side, a mirror of Westgate. Same low finding for compose.",
"S14":"Nothing changed, rightly: the new ground at I-11 is inside the gold stable (R-06), the one at H-11 a small niche at the wall (W-07).",
"whole":"Ways, walls, landmarks and remaining names match the original; rooms, shop names, exit labels and arrows are gone as they should be. The street and the game map show no further change. "+same}
new=[
{"role":"cartographer","cell":"D-8/d3","box":[536,1010,566,1036],"ids":["wall-16","wall-46","floor-41"],"severity":"low","category":"missing",
"title":"The upper landing of the stairwell runs into the lower hall without a line",
"text":"At (540, 1018) to about (554, 1027) the landing (8.85 yalm) ends at a wall; the small space south-west of it, round (546, 1027), is the lower hall at about 1 yalm. The height map and mg view show it. The map draws both as one floor, so the landing seems to have a nook. In the original the guild's door was here; now nothing explains it. Right: carry the landing's edge on from the end of wall-16 at (540, 1018) to wall-46 near (554, 1026), one straight line. Leave the flights, wall-46 and the rest as they are."},
{"role":"compose","cell":"F-10/d2","box":[742,1240,820,1306],"ids":["wall-48","wall-49","wall-51","wall-52","wall-54","wall-55"],"severity":"low","category":"design",
"title":"Behind the closed gates the dashed sides are darker than the solid ones",
"text":"The solid sides next to the closing wall have half opacity (data-unreached, F-03), but the dashes compose adds beyond them on the context floor keep the usual strength. One wall so gets darker the farther it is from where people walk, with a dark spot where the two overlap. Right: the dashes of a way nobody can reach are as pale as its solid sides. Also in: L-10, I-7."}]
json.dump({"format":"remapster-review-delta/1","summary":"The event map follows its original closely: all 16 interiors and all four exits are gone and every opening left by them is closed. Nothing misleads a player. Two low blemishes: a missing edge in the stairwell at D-8, and dashes darker than the solid walls behind the three closed gates.","remarks":{},"coverage":cov,"new":new,"changes":[]},open("out/review-delta.json","w"),indent=1)
open("out/report.md","w").write("""# Review r0, 185/0 Dynamis - San d'Oria

Two low findings, none that sends the map back.

Unsure of:

- **Walkways without a way up** (handoff walkways-cut-off): some walkways could only be reached through rooms that are now gone. The brief does not list these pieces as unreached, and I did not check each one for another way up. I raised nothing; the lines keep full strength. An editor who knows the event may want them paler (F-03).
- **The stairwell at D-8**: the missing landing edge is a small thing. The line closes off a small patch of the lower hall, so a cartographer may judge that it reads worse.
- **The three closed gates**: the 3D pictures show no door or barrier there, only the open arch. They are closed because the exits are gone and the walkable floor ends (E-01).
- **Victory Square** stands 1.2 px from the stair walls (N-06 asks for 3), and the South Auction House leader crosses two lines and ends on no floor. Both are exactly so in the approved original, so neither is raised.
""")
