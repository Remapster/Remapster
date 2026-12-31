import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The arena, ramp, corridor and round hall read clearly as one closed way, and shapes and heights match the data. The platform and the two side chambers step back as parts nobody can reach. One low finding: built wall lines beside a floor drawn as natural ground."
d['new']=[{"role":"cartographer","cell":"H-10","box":[912,1053,1136,1635],
"ids":["wall-t4fc9c","wall-3","wall-t6ec66","wall-t93f52","wall-te9a16","wall-t312a5","wall-ta1692","wall-t4090d","wall-taf942","wall-taeb5e","wall-t05f74"],
"severity":"low","category":"design","title":"Built walls beside natural ground in the corridor and round hall",
"text":"The gate, corridor and round hall have straight built walls (rm-s-wall_built), but their floors, floor-7 and floor-8, are natural ground (rm-f-floor_field). W-01 lets the line follow the ground beside it. The texture and the 3D view show the same rough stone here as in the arena, with no joints or tiles, on floor and walls alike. Right would be one kind at each place: with the floor as it is, these eleven walls as rm-s-wall on the same points. If you hold the corridor and hall to be laid stone, give floor-7 and floor-8 rm-f-floor_built instead and say why. Also in: H-8, H-9, G-11, H-11, I-11, G-12, H-12, I-12, G-13, H-13, I-13."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
