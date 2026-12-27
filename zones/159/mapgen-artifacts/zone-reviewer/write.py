import json
new=[
{"map":"159/2","role":"decorator","cell":"J-7","box":[1262,838,1430,960],"ids":["exit.zone_line:z4fc"],"severity":"medium","category":"missing",
 "title":"The cave at J-7 leaves the zone with no arrow and seems to join the cave at K-7",
 "text":"Two caves lead to Den of Rancor here: the one of the long hall (fades out near 1332,900) and the one of the north-eastern stairs (fades out near 1420,945). They share one label, which E-05 allows, but only the second has an arrow. The open end of the first points at the side of the second, about 25 px away, so a player reads one cave that joins the long hall to the north-eastern stairs. In the data they are two separate ways out (z4fg and z4fc in exits.json); every other exit on the zone's maps has its arrow. Right: an arrow from the end of each cave towards the one name, as the sheet of E-05 shows, clear of the walls and of the other cave. If a label can hold one arrow only, give the J-7 cave an exit label of its own, with its arrow."},
{"map":"159/3","role":"cartographer","cell":"I-8","box":[1107,973,1197,1062],"ids":["floor-37","floor-38"],"severity":"medium","category":"design",
 "title":"The garden has patches of natural ground that the same garden on 159/1 and 159/2 does not have",
 "text":"The zone has three gardens of one kind: a paved terrace and walkway with a pond round it (159/1 F-9 to F-10, 159/2 G-8, 159/3 I-8). The texture shows the same moss over the paving in all three. 159/1 and 159/2 draw plain laid floor; only 159/3 lays floor-37 and floor-38 in the natural tone on it, with stepped edges, and they read as lower floor or a second path. One kind of thing has one drawing (Z-01), and the ground is laid stone with moss on it (F-01). Right: laid floor over the whole garden, as on the other two maps. The pond and its edge stay, and so do ledge-1 and ledge-2."},
{"map":"159/1","role":"cartographer","cell":"I-6","box":[1139,777,1165,817],"ids":["floor-17","floor-18","floor-19"],"severity":"low","category":"design",
 "title":"The ways out to Yhoator Jungle have dashed sides here and solid ones on 159/2 and 159/3",
 "text":"The way past each of the three exits has dashed sides on this map. The same built corridors to the same zone are solid and fade out on 159/2 (H-5) and 159/3 (E-7), where their floors have data-covered=\"no\"; floor-17, floor-18 and floor-19 have no such mark, so compose judged them covered. Nothing sets these corridors apart from those on the other maps. Right: solid sides that fade out, with data-covered=\"no\" on the three floors. Also in: F-5, J-3."}]
json.dump({"format":"remapster-review-delta/1",
 "summary":"The four maps fit together: the three passages between 159/1, 159/2 and 159/4 are open at the same places on both sides, names are spelled alike, and walls, stairs and one-way arrows look as if one hand drew them. One cave exit on 159/2 has no arrow and seems to join its neighbour, the garden on 159/3 is drawn otherwise than its two twins, and the exits of 159/1 are dashed where the other maps have solid sides.",
 "new":new,"changes":[]},open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Zone review r0, 159 Temple of Uggalepih

Three findings: two medium (159/2 decorator, 159/3 cartographer), one low (159/1 cartographer).

## Unsure

- **Western passage from 159/2 to 159/4.** At 159/2 (1089, 1280) the upper corridor from the gallery lies exactly over the lower corridor to the kitchen, about 9 yalms above it and just as wide. Both are drawn, but they look like one corridor, so nothing on 159/2 shows that a way to 159/4 leaves from the gallery there. The eastern one is clear. The style guide has no answer for two ways that cover each other exactly, and the height tone does not differ at 9 yalms. This is no finding, but a question for the editors.
- **Which garden is right.** I took the plain floor of 159/1 and 159/2 as the pattern, as the moss grows on paving. If the editors want moss shown, those two maps should change instead.
- **Garden ledges.** 159/3 has a dark ledge where the terrace ends at the pond; 159/1 and 159/2 have only the thin pond edge there. I did not measure the drops exactly, and raised nothing.
- **Length of the ways out.** 159/3 draws its cave to Den of Rancor to the end of the data and its Yhoator Jungle corridor with all its bends; 159/1 and 159/2 stop soon after the exit. E-02 allows both, so it is no finding.
- **Arrow for the second cave.** I do not know whether one label can hold two arrows; the finding names a way round it.

Not checked in 3D: the one try, at the cave mouths of 159/2, gave no picture. I judged from the maps, textures and height maps.
""")
