import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The five new tunnel steps are drawn as asked: each ledge runs from wall to wall, and each red arrow crosses it towards the lower side. Every exit, passage, hall and bridge is there and open, and nothing of the last run was lost. What is left are blemishes: the tail of one red arrow touches a wall, and the floor's height tone is uneven in a few places."
d['remarks']={k:"followed" for k in ["cartographer:tunnel-steps","cartographer:tunnel-steps-m6-g12","decorator:tunnel-step-arrows","decorator:tunnel-step-arrows-m6-g12"]}
d['new']=[
{"role":"decorator","cell":"G-12/a1","box":[824,1490,870,1506],"ids":["one-way-g12"],"severity":"low","category":"design",
 "title":"The tail of one-way-g12 touches the tunnel's north wall",
 "text":"The arrow's tail ends at (848, 1498), right against the lower edge of wall-t6c40b, so tail and wall run into each other. E-09 asks for about 2 px free on both sides; the other four arrows keep a gap. South of the arrow there is room. Right is the same arrow about 2 px farther south, crossing ledge-79 near (842, 1500), in the same size and direction. That stays at the spot tunnel-step-arrows-m6-g12 names."},
{"role":"compose","cell":"I-5/c2","box":[1138,594,1162,616],"ids":["floor-1"],"severity":"low","category":"wrong",
 "title":"The height tone changes in ragged little patches on the ramps",
 "text":"The tunnel climbs evenly from 0 to 10 yalm between y 583 and y 630 (L0, x 1152), but the step from one shade to the next is no clean edge across the way: small light patches of #f0d9a8 lie along both walls near (1142, 610) and (1157, 604), and a darker corner stays between them at (1154, 605). They follow rims of rock at the walls, each far under 40 square yalms, and such a patch has no tone of its own (H-04). Right is one edge across the way from wall to wall at each step of tone (H-02). Also in: J-7 near (1225, 874), F-9 near (788, 1196), K-6 near (1408, 806), D-11 near (456, 1428), I-13 near (1092, 1595)."}]
d['changes']=[
{"id":"F001","status":"open","why":"The darker patch between x 1362 and x 1376 is still there, #e2c07d between #f0d9a8 on both sides, on floor that climbs from 7.7 to 10.1 yalm."},
{"id":"F009","status":"fixed","why":"The road to Wajaom Woodlands goes lighter in steps again, from #eac883 at (1090, 1590) to #f2deb5 at (1180, 1696), and the roads at (1090, 890) and (1830, 672), both at 10 yalm, have one tone, #f0d9a8. The roads in F-9 and I-7 go lighter as they climb too."},
{"id":"F010","status":"open","why":"The west walk still turns darker at y 817 with a hard edge, down to its end at y 857, though it is level at about 6 yalm (L1, x 1322)."}]
json.dump(d,open(p,'w'),indent=1)
print(len(d['coverage']))
