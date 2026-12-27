import json,re,pathlib
r=pathlib.Path(__file__).resolve().parent.parent
ids=[i for i in re.findall(r'id="(wall-t\w+)"[^>]*data-h="52.00" d="M[\d,]+ L[\d,]+"',(r/"maps/3/walls.svg").read_text())]
assert len(ids)==18,len(ids)
d={"format":"remapster-review-delta/1",
"summary":"The four maps fit together: every passage lines up and is open on both sides, and the walls, stairs and tones look like one hand. Map 3 lacks two things that map 4 draws: the round daises in the halls, and the sealed corridor ends.",
"new":[
{"map":"162/3","role":"decorator","cell":"H-8","box":[940,1006,1044,1106],"ids":[],"severity":"medium","category":"missing",
"title":"The five daises of the main hall are not drawn, map 4 draws the same ones",
"text":"The main hall has five raised round daises with three claws, at about (949, 1016), (1035, 1016), (950, 1096), (1035, 1096) and, in the sunken cross, (992, 1056). The height map shows them as stars, and mg view shows the same thing as at the three places where map 4 has a circle (dais-north, dais-south and dais-hidden on 162/4). On map 3 the hall is empty, so one kind of thing is drawn on one map and left out on the next (Z-01). They also matter here: the cross lies 4 yalms below the four corners, with a ledge all along it and no stairs. Right: a circle at each of the five spots, drawn as on map 4 (rm-s-decoration, r 7, layer decorations), with no label. Centre each on the height map. Also in: G-8, G-9, H-9."},
{"map":"162/3","role":"cartographer","cell":"H-7","box":[1024,832,1152,938],"ids":ids,"severity":"low","category":"missing",
"title":"The nine sealed corridor ends are not drawn, map 4 draws its six",
"text":"Each of the three outer halls has three short corridor ends in the data, 12 px wide and 22 px long, behind its closed wall. North-east hall: west at y 858 to 870, north at x 1114 to 1126, east at y 922 to 934. South-east hall: north at x 1178 to 1190, east at y 1178 to 1190, south at x 1114 to 1126. South-west hall: west at y 1178 to 1190, south at x 858 to 870, east at y 1242 to 1254. Map 4 has the same kind of ends and draws them as floor with paler walls (its group sealed-corridors), as F-03 has it for parts nobody can reach; map 3 leaves them all out (Z-01). Right: the floor of each end, and its two side walls from walls.svg (the ids here) with data-unreached=\"1\". The hall's own wall stays closed. Also in: I-7, I-9, G-9, G-10."}],
"changes":[]}
(r/"out/review-delta.json").write_text(json.dumps(d,indent=1)+"\n")
(r/"out/report.md").write_text("""# Zone review r0, 162 Castle Zvahl Keep

All ten listed passages line up and are open on both maps. Two findings, both on 162/3: five daises (medium) and nine sealed corridor ends (low).

## Unsure of

- **Daises.** The game map draws them on neither map. I took map 4 as right, because they are the only things to find one's way by in these halls. If the editors want none, the three circles on map 4 go instead.
- **What the daises do.** I think they are warps: map 3's sunken cross has no stairs up to the corners. The data I have does not say so, and `passages.json` lists no warp. A sign for warps is not built yet (P-01), so I ask only for the circle.
- **Sealed corridor ends.** The game map leaves them out on both maps. F-03 speaks of "a whole part of a map", and these are only 22 px long, so leaving them out on both would also be one hand. That is why it is low.
- **Gallery of map 2.** It lies above the great hall of map 1. The thin strips of walkable floor that map 2 has over the hall are not drawn. I took them for tops of walls and railings and did not look at them in 3D.
""")
