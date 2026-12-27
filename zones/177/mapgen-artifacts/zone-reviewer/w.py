import json
d={"format":"remapster-review-delta/1",
"summary":"The three finished maps do not touch each other: each meets only map 1, which is not finished, and each is open where passages.json puts that passage. Titles and stairs agree, and no floor is on two maps. They are not drawn by one hand, though: 177/9 has laid floor and straight built walls where 177/5 and 177/6 have natural ground and uneven walls, over the same rock in the game. The round tiled floors and the small rooms also differ from map to map.",
"new":[
{"role":"cartographer","map":"177/9","cell":"H-8","box":[838,711,1210,1296],
"ids":["floor-1","floor-2"]+["wall-%d"%i for i in range(1,22)],
"severity":"medium","category":"wrong","title":"177/9 is drawn as built, its ground is the same rock as on 177/5 and 177/6",
"text":"All floor here is rm-f-floor_built and every wall rm-s-wall_built, straight with sharp corners. 177/5 and 177/6 have rm-f-floor_field and rm-s-wall for the same kind of corridors, halls and stairs. The texturemap shows the same mottled grey stone on all three, and mg view (177/9 at 1040,1024 and 960,1280; 177/6 at 1152,960; 177/5 at 896,1088) shows bare, uneven rock walls and no tiles in the corridors and on the stairs. So W-01 and F-01 ask for natural here, and Z-01 for one hand. Right: the floor as rm-f-floor_field, the short way past the passage (floor-2) too, and the walls as rm-s-wall, following the traced lines as simply as 177/6 does, small rooms included. The one laid floor is the round tiled middle of the north-east hall, centre about (1152, 768), radius about 35 px: keep that as rm-f-floor_built, as floor-3 on 177/6. The hall's door at (1152, 832) can then narrow at the rock neck, as at the same door on 177/6 (896, 1088), in place of the two short straight pieces at the ends of wall-9 and wall-11. Keep every opening and the passage open. If the walls of the stairs move, the stair lines have to meet them again."},
{"role":"cartographer","map":"177/5","cell":"I-7","box":[1117,861,1315,1187],"ids":["floor-3"],
"severity":"medium","category":"missing","title":"The tiled middles of two halls are missing on 177/5",
"text":"The north-east hall and the east hall have a round floor of six-sided tiles in the middle, clear on the texturemap: centres about (1152, 896) and (1280, 1152), radius about 35 px. Here both are plain natural ground. 177/6 draws the same tiled middle in its south-west hall as laid floor (floor-3 there, radius 35). F-01: laid floor has its own colour, and one map can have both. Right: a disc of rm-f-floor_built in each of the two halls, cut out of the natural floor as on 177/6, with no wall line round it. The west hall at (960, 960) has no tiles and stays as it is. Also in: J-9."},
{"role":"cartographer","map":"177/5","cell":"I-8","box":[971,971,1211,1211],"ids":["wall-t9dba5","floor-3"],
"severity":"low","category":"design","title":"The four small rooms are circles here and crosses on 177/6 and 177/9",
"text":"The small rooms at (1190, 992), (1190, 1056), (992, 1190) and (1056, 1190) are drawn as circles. In the traced walls they are crosses with four short, blunt arms, the same shape as the small rooms of 177/6 and 177/9, which are drawn as crosses. Z-01 wants one style for one kind of thing, and the shape is that of the data, though the game map simplifies it to a circle. Right: the cross with soft corners, as at (858, 992) on 177/6, with the openings to the corridor as they are. Also in: H-9, I-7, G-9 only where the outline reaches them."}],
"changes":[]}
d["new"][2]["text"]=d["new"][2]["text"].replace("Also in: H-9, I-7, G-9 only where the outline reaches them.","Also in: H-9.")
json.dump(d,open("out/review-delta.json","w"),indent=1,ensure_ascii=False)
open("out/report.md","w").write("""# Zone review r0, 177 (Ve'Lugannon Palace)

Looked at: 177/5, 177/6 and 177/9, whole beside the game map, with their texturemaps, heights and traced walls, and in 3D.

Three findings, all for the cartographer: 177/9 is drawn as built where the ground is rock (medium), two tiled hall floors are missing on 177/5 (medium), and the small rooms of 177/5 are circles where the other two maps have crosses (low). None on 177/6.

## Unsure

- **Built or natural.** The zone is a palace, and its corridors are regular. I went by the ground in the game: bare rock without tiles, and uneven walls. If the editors would rather have the whole palace built, 177/5 and 177/6 must change instead of 177/9. The six maps still to come should follow the same choice.
- **Small rooms.** The game map draws circles, the data has crosses. I chose crosses because the style guide takes shape from the data and two of the three maps have them.
- **Passages.** All eight lead to or from map 1, which is not finished. I could only check that 177/5, 177/6 and 177/9 are open at their own ends. The other side is still to be seen.
""")
