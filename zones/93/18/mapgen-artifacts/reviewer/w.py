import json
d={"format":"remapster-review-delta/1",
"summary":"The lift in the north of the hall now stands at its true place as a plain platform, with the label Elevator clear beside it. Walls, floor and passages are as they were: true to the data, with every way open. Only the short terrace drops of F001 are still without a line.",
"remarks":{},
"coverage":{
"G-7":"unchanged: tunnel to 93/15 open and fading, its mouth into the hall open; clean",
"H-7":"the platform's top edge fits the deck and keeps clear of pillar wall-1; the terrace nose still has no line (F001)",
"G-8":"the E of Elevator stands clear of ledge-4 and of pillar wall-3: the tool counts the text box, the letters keep about 6 px; terrace nose as in F001",
"H-8":"platform over the lift's deck, label just below it and clear of wall-2 and wall-4, where the tool again counts only the text box; the open crane stays out; terrace noses as in F001",
"G-9":"unchanged: west end of the side chamber fits the data; clean",
"H-9":"unchanged: chamber and tunnel fit the data, the ramp goes from shade to shade; clean"},
"new":[],
"changes":[
{"id":"F001","status":"open","why":"The cartographer has not run since; ledge-1 to ledge-4 are as before and the terrace noses still have no line. It stays low: a short line, or a refusal because it would be clutter, settles it."},
{"id":"F002","status":"fixed","why":"The rectangle elevator, 978-1008 by 956-970, lies on the deck in the texture and the height map, and the 3D view shows the roofed lift tower there. The label reads well, between the platform and the pillars. Leaving out the low end ramps is fine for a plain platform (E-10). Likeness to 93/1 and 93/2 cannot be seen from this sandbox."}]}
json.dump(d,open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Review r0 after the zone review, map 93/18

F002 is fixed: the lift is drawn on its deck and named. In my last review I took the roles' word that it was a winch, and wrote so; the 3D view shows a roofed lift tower. F001 (low) is still open, as the cartographer has not run since.

Not sure of:

- **Likeness to 93/1 and 93/2 (Z-01).** This sandbox does not show them. The zone reviewer should compare the shape, the paper colour inside the platform and the label's type, `door`, the smallest.
- **The label tool.** It says NOT OK for Elevator, 0.4 px from wall-3 and 1.4 px from wall-4. That is the text box; the letters themselves keep about 6 px.
- **The shelves.** By the height map nobody gets up, but `walkable.geojson` joins them to the hall. Not tried in the game.
- **The passages.** Rock stands in the ways to 93/17 and 93/7 in the 3D view. The map leaves all three open, as the brief and E-01 have it.
""")
