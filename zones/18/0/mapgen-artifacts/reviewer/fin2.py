import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="All four new remarks are followed: the Spire is the tower from the front on plain floor with full lines, without an arrow, and the 38 grid signs stand at their places. The two older remarks still hold. The map reads clearly; the only finding is a small one, on the feet of five grid signs that break the edge line."
d['remarks']={k:'followed' for k in ["cartographer:spire-ground-plain-floor","decorator:spire-tower-from-front","decorator:spire-no-exit-arrow","decorator:grid-signs-at-edges"]}
d['new']=[{"role":"decorator","cell":"E-11/c3","box":[630,1408,637,1422],
"ids":["grid-edge-16","grid-edge-18","grid-edge-19","grid-edge-26","grid-edge-37"],
"severity":"low","category":"correctness","title":"The feet of five grid signs break the edge line and reach onto the floor",
"text":"Where the edge slants, one foot of each of these five signs lies on top of the wall line, hides about 5 px of it and ends 1.7 to 2.6 px past its middle, partly on floor. Measured from decor.svg against floor-L0 in drawing.svg. The remark grid-signs-at-edges says that no piece lies on floor. Right is a line that runs on unbroken, with the foot ending at its outer side. Move each sign 2 to 3 px away from the floor, with its turning point: grid-edge-19 (foot x 632), grid-edge-16 (x 1594) and grid-edge-18 (x 1339) east, grid-edge-26 (y 985) south, grid-edge-37 (x 1542) west. Their size, turn and place along the edge stay, and so do the other signs. Also in: L-9, J-9, J-10, I-8, L-10."}]
d['changes']=[]
c=d['coverage']
c['E-11']="top foot of grid-edge-19 breaks the slanted line and reaches about 2.6 px past it (raised); platform clear; _0i7 is the lid in the floor"
c['L-9']="ground open to the closed south end; lowest foot of grid-edge-16 breaks the slanted line (raised with grid-edge-19)"
c['J-10']="grid-edge-17 clean; top foot of grid-edge-18 breaks the line (raised with grid-edge-19); the platform is the Hall of Transferrence spot, no name due"
c['J-9']="closed end of the narrow way; platform clear; top foot of grid-edge-18 breaks the line (raised with grid-edge-19)"
c['I-8']="no seam at y 996, wall-25 joins the outline; grid-edge-26 covers the corner of the line (raised with grid-edge-19)"
c['L-10']="closed south end, no exit there; one foot of grid-edge-37 just passes the line (raised with grid-edge-19)"
c['H-9']="Spire whole, free floor all round; grid-edge-7 fills its bay and touches the line on both sides, but the line stays whole enough and no floor is covered"
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
