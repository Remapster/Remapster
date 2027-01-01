import json
p='out/review-delta.json'; d=json.load(open(p))
d["coverage"].update({
"G-9":"Junction open on all sides, doorway _jk0 8 px wide, as before.",
"H-9":"Round chamber with rock and ledge, south junctions and corridor open and joined, as before.",
"G-10":"The way to 56/5 through the gate _1ke is open, dashed, fading out, as before.",
"H-10":"West and middle store rooms with three decks at full strength and their flights, as before.",
"I-9":"Junction and the tunnel to 56/4 through the gate _1kf open, as before.",
"I-10":"The deck at (1103,1253), ledge-t8a7b4, is still at full strength like the decks beside it (ticket-2026-12-31); the east deck and its flight are right."})
d["coverage"]["H-8"]+=" At the outer wall ledge-43 and ledge-42 close a strip where the floor has no step: raised."
d["coverage"]["F-8"]+=" At the outer wall ledge-41 closes a strip without a step: raised with H-8."
d["coverage"]["J-7"]+=" At the outer wall ledge-44 closes a strip without a step: raised with H-8."
d["changes"]=[
{"id":"F008","status":"fixed","why":"All four rock steps have their ledge line, and each line lies on the break in the heights. That ledge-43 ends on the standing rock is right: the drop runs up to the rock, and the ground behind it is one floor with the slope east of the rock. F008 is no duplicate of F004: that one was about the pit marks of the eight basins, this one about rock steps beside them. It stays settled."},
{"id":"F009","status":"fixed","why":"Both ways past the gates have dashed sides that fade out, like the seven others; no shape changed."}]
d["new"]=[{"role":"cartographer","cell":"H-8/c1","box":[1039,977,1049,983],"ids":["ledge-43","ledge-41","ledge-42","ledge-44"],"severity":"low","category":"correctness",
"title":"The new ledges close a strip at the outer wall where the floor has no step",
"text":"My finding F008 asked for the lines from the outer wall on; that was not exact. Right at the wall the heights have no break, so people can walk onto the upper ground there (W-05: a ledge has a gap where the heights show a smooth slope). At ledge-43 the floor runs on without a break at x 1041 to 1043; the drop is 0.5 yalm at x 1045, 1.1 at 1047 and 1.5 at 1048. mg view --of zone from (1046,968), yaw 190, pitch -25, shows the rock face sink to nothing before the wall. It counts most at ledge-43, as its other end is shut by the standing rock. Right looks like this: each of the four lines begins where the drop reaches about 1 yalm or a little more, far enough from the wall (more than 6 px) that compose does not join the two: ledge-43 at about (1048,981), ledge-41 at about (792,1045), ledge-42 at about (1000,1003), ledge-44 at about (1237,920). The inner ends and all else stay. Also in: F-8, J-7."}]
d["remarks"]={}
d["summary"]="The ticket's deck is still at full strength and no red arrow is on the map. Both findings of the last review are put right: the four rock steps on the hall floors have their ledges, and all nine gates have dashed sides. Every passage is open. One blemish is left: at the outer wall the new ledges close a narrow strip where the floor has no step."
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
r=open('out/report.md').read()
i=r.index('## Routes')
r="""# Review r1 of map 56/3 (Periqia), for the ticket of 2026-12-31

All 22 cells were looked at again. The deck at (1103,1253) is still at full strength, and no red arrow is on the map. F008 and F009 are fixed. There is one new finding, low: at the outer wall the four new ledges close a narrow strip where the floor has no step. My own text in F008 had asked for that.

"""+r[i:]
r=r.replace("Raised: the rock step at (802,1047) has no line.","The rock step at (802,1047) now has its line (ledge-41); people pass its open inner end.")
r=r.replace("Raised: the rock step at (990,1001) has no line.","The rock step at (990,1001) now has its line (ledge-42); people pass its open inner end.")
r=r.replace("Raised: the rock steps at (1050,982) and (1238,928) have no line.","The rock steps at (1050,982) and (1238,928) now have their lines. Raised: ledge-43 also closes the strip at the outer wall, where the floor has no step.")
r=r.replace("Raised: the sides past _1k4 are solid.","Clear; the sides past _1k4 are dashed now.").replace("Raised: the sides past _1k2 are solid.","Clear; the sides past _1k2 are dashed now.")
a=r.index('- **Solid sides'); b=r.index('- **Other maps of the zone.**')
r=r[:a]+"""- **The ground behind ledge-43.** The drawing leaves one way up, between the standing rock and the basin. The heights are even there, but `stops.geojson` has an unseen wall along the basin's rim from (1078,983) on, which may make that way very narrow. Nobody has tried it in the game.
- **The strip at the outer wall.** It is about 3 px (2 yalm) wide in the data. It is small enough that an editor may leave the lines as they are.
- **Rock steps.** That people cannot walk up them comes from the heights and the 3D view, not from a try in the game. The other maps of the zone with the same halls may lack these lines.
"""+r[b:]
r=r.replace("## Lines of the tools that are no finding\n\n","## Lines of the tools that are no finding\n\n- `lint` names three loose ends: the inner ends of ledge-41, ledge-42 and ledge-44, which stop in the open on purpose, where the step ends.\n")
open('out/report.md','w').write(r)
