import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The four remarks of 2026-12-29 are all on the map: the ridge tunnels have full strength, the five tunnel drops have their red arrows, exit z05c has its arrow and Bearclaw Pinnacle stands as a mountain. Every way, ledge and exit can be read, and nothing of the earlier work is lost. Two blemishes are left, both low."
d['remarks']={
"cartographer:ridge-tunnels-full":"followed: no wall of drawing.svg has data-unreached any more, wall-91 to wall-133 have the strength of the other covered ways, and the lower storeys stay broken off under the upper ones",
"decorator:tunnel-drops":"followed: five arrows at 0.3 of the size at the named places; by the L0 heights each points from the higher to the lower side (1.1 to 3.3 yalm)",
"decorator:z05c-arrow":"followed: shaft and head stand from 1196,944 to 1234,944, clear of both names",
"decorator:bearclaw-pinnacle":"followed: six joined peaks at about 1093-1231, 1085-1204, the highest at 1160,1085, larger than the mountains round it; the name of z052 is gone and its arrow points at the mountain"}
d['coverage']['I-8']+=" (bearclaw-pinnacle)"
d['new']=[
{"role":"cartographer","cell":"E-9/c1","box":[576,1036,658,1106],"ids":["wall-25","wall-26","wall-27","wall-28","wall-29","wall-30","wall-31","wall-32"],"severity":"low","category":"design","title":"The eight ice cracks are too narrow for their fill to show",
"text":"The cracks are drawn 5 px wide between the middles of their lines (wall-27: x 642 to 647), so inside the lines only about 3 px of brown are left and at normal size they look like dark specks. W-12 (2026-12-29) asks that a crack narrower than 12 px is drawn 12 px wide, so that the fill shows. In the L0 heights the cracks are about 2 to 4 px wide and 12 px long. Right: each of the eight keeps its middle, its direction and its data-pit mark and becomes 12 px wide, and somewhat longer where it needs that to still look like a crack. Also in: E-8, G-10, F-11."},
{"role":"compose","cell":"I-9/b1","box":[1092,1084,1232,1206],"ids":["bearclaw-pinnacle-shade"],"severity":"low","category":"design","title":"The shading of Bearclaw Pinnacle is paler than that of the other mountains",
"text":"The shaded sides of the new mountain are rm-f-rock (#c9ad7c). Those of every mountain stencil beside it are clearly darker, so the landmark that should stand out looks fainter than its neighbours. The decorator's handoff pinnacle-drawn says why: the stencil's wash has no class in tokens.css. Right: a class with the wash of rm-mountain, and that class on bearclaw-pinnacle-shade."}]
d['changes']=[
{"id":"F003","status":"fixed","why":"z05c has its own arrow now, from the end of its way at 1196,944 to 1234,944 (remark z05c-arrow)"},
{"id":"F007","status":"fixed","why":"at zoom 6 the tone runs evenly over both falls, down to the ledges at x 684 and y 1236; the stepped edge at x 710 to 720 and at y 1200 to 1218 is gone"}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
