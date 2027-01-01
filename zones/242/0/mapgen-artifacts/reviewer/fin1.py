import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="Both findings of r0 are fixed: the stairs go on past the cut at K-10 and fade, the terrace strip is closed off from them, and the climb shows in several soft steps of tone. What is left is shading by compose: a blotchy fade at K-9 and K-10, and a thin pale edge along the hall wall."
d['remarks']={}
d['new']=[
{"role":"compose","cell":"K-9/c4","box":[1377,1182,1478,1230],"ids":["floor-5"],"severity":"medium","category":"readability",
"title":"The fade at the top of the stairs is blotchy",
"text":"On floor-5, the short way past the cut, the tone does not go on from the stairs. West, near px 1385,1213, lies a brown patch; in the middle, near 1410,1210, a bright one; east, near 1460,1215, a yellow one with a seam at y 1229. Under wall-3, near 1460,1185, a pale strip comes back beyond the end of the fade. It shows at zoom 1 too, at the only way to the Ground Floor. The cartographer's handoff stairs-end gives the cause: the height map there has the hall and the terrace, about 26 yalms lower. What right looks like: floor-5 takes the tone of floor-4 at the cut, about -4, and fades evenly to paper (E-02), without the hall's shadow or ground tone on it. Also in: K-10, L-9."},
{"role":"compose","cell":"K-10/a3","box":[1366,1258,1378,1310],"ids":["wall-t1fadc","wall-tcef30"],"severity":"low","category":"correctness",
"title":"A pale sliver of the stairs' tone shows on the hall side of the wall",
"text":"Along the wall between hall and stairs a thin pale edge, about 1 to 2 px wide, lies on the hall's ground outside the line, clearest near px 1373,1280. The shading should stop under the wall line, so that no corner of it shows on the other side (W-01). Also in: E-10, E-11, G-12, H-12, J-11, J-12."}]
d['changes']=[
{"id":"F001","status":"fixed","why":"The stairs now run 44 px past the cut between their two side walls and fade, so they read as going on. The terrace strip is closed against them by wall-3 at its side and end; nothing suggests a step across any more. The strip's hidden corner under the stairs is a fair price. The uneven tone in the fade is compose's and has its own finding."},
{"id":"F002","status":"fixed","why":"The stairs climb from the terrace's tone to clearly lighter in soft steps along their length, and at K-10 they stand apart from the terrace. -1.19 for the highest point is fine, as the scale allows no lower one."}]
json.dump(d,open(p,'w'),indent=1)
r=open('out/report.md').read()
r=r.replace("# Review r0 of","# Review r1 of").replace("Two findings: one medium (the top of the stairs at K-10), one low (the tone of the stairs).","Both findings of r0 are fixed. Two new ones go to compose: one medium (the blotchy fade at the top of the stairs), one low (a pale edge along the hall wall). None is left for a role.")
r=r.replace("Clear up to the top; there the end does not read as the way on. Raised.","Clear to the top, where the steps now go on and fade (walked again in r1). The fade is blotchy: raised for compose.")
r=r.replace("The picture suggests a step onto the stairs at K-10; in 3D a solid wall stands there. Raised with the first.","Closed at its end and towards the stairs, as in 3D (walked again in r1).")
r=r.replace("drops lists eight short spots of 1.5 yalms, 11.7 yalms in all.","drops lists eight short spots of 1.5 yalms, and since r1 two more at K-9 and K-10 where the stairs' new end lies over the root's foot and the terrace; those two are covered on purpose.")
r=r.replace("## Unsure\n","## Unsure\n\n- The end of the stairs (K-9): the root's foot now opens into it, and wall-3 stands over its east third. I read it as stairs that go on and fade; somebody else may see a closed nook until the fade is even.",1)
open('out/report.md','w').write(r)
