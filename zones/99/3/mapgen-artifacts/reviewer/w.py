import json
d={"format":"remapster-review-delta/1",
"summary":"The map is its approved original with two rubble pillars added in the hall, at the right spots. The stairs taken over from the original are in the game here too. One blemish: the ways past both passages have dashed sides, where the original now has solid ones.",
"remarks":{},
"coverage":{
"S1":"The way past the passage to 99/2 is open, 32 px long and fades out. Its sides are dashed, on the original solid: raised as new finding. The stairs beside it are thin and faint, and the steps are there in 3D.",
"S2":"Both rubble pillars stand where the height map and texture have them, closed and round, with paper colour inside, and leave room to walk round. Hall walls, pool and both openings are as on the original.",
"S3":"The way past the passage to 99/4 is open, 32 px long and fades out. Dashed sides as at S1, same finding. The stairs beside it match steps seen in 3D.",
"whole":"Same ways, hall, pool and stairs as the original; only the two pillars and the dashed ends differ. Game map and texture show no other way, wall, road, water or building. No exits, so no arrows or names to check."},
"new":[{"role":"cartographer","cell":"F-9/d2","box":[800,1114,832,1126],"ids":["floor-2","floor-5"],
"severity":"low","category":"design",
"title":"Ways past both passages are dashed, on the original solid",
"text":"floor-2 and floor-5 have data-covered=\"yes\", so their sides are dashed. The original as it is now on master has the same two ways, equally long, with data-covered=\"no\" and solid sides that fade out. The game does not differ here: in 3D the same stone vault lies over the way before and after each passage, and the walls before it are drawn solid. The game map draws the sides solid as well. Right: data-covered=\"no\" on floor-2 and floor-5, their length as it is (F001 stays fixed). Also in: H-11 (floor-5, box 992,1370 to 1024,1382)."}],
"changes":[]}
json.dump(d,open("out/review-delta.json","w"),indent=1)
open("out/report.md","w").write("""# Review of 99/3, Castle Oztroja [S], regeneration after 151/3 changed

One new finding, low: the ways past both passages (F-9, H-11) have dashed sides here and solid ones on the original. The rest is right: the two rubble pillars, the hall, the pool and the stairs taken over from the original. In 3D I saw steps in the west passage and in the last two flights of the south passage; for the first flight there (x 1086 to 1060) I saw only that the floor climbs about 4 yalm.

## Unsure

- **Dashed or solid.** E-02 asks for dashes where rock lies over the way, and a stone vault does lie over both. But it lies over the whole corridor, whose walls are solid, and the original says "not covered" for both ways. I went by the original. My last review accepted the dashes, when the original still had short ends without side walls. If the editors want dashes, 151/3 needs them too.
- **The other side of the passages.** F001 said that 99/4 has dashed sides at its end of the passage. I cannot see 99/4 or 99/2 as they are now, so solid sides here may differ from theirs.
""")
