import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The cave is drawn as the game map has it, on the true floor of the data: every way is open, all five passages run on and fade, and no wall is missing or in the way. Leaving decor.svg and labels.json empty is right, as the game map draws only walls and the title. One small blemish is left, a hard corner in the east arm."
d['coverage']['H-8']="way with door _3l2 is open at its true width of about 17 px: the doors tool says wall through only because the box of the door is wider than the way; the 1.9 yalm drops there are thin rims of the door frame, in 3D the ground runs through without a ledge"
d['coverage']['G-9']="southwest chamber right, _3la and _3lb open, way past to 129/6 fades; the rock column stands free and high in 3D, about 15 square yalms, so its outline is right; the drops at both doors are rims of the door frames"
d['coverage']['H-9']="south half of the hall and the crooked way to 129/7 follow the floor, with the small bay at (1058, 1132) that the data has; the shells are left out rightly: the game map draws none, and the 1.6 yalm drops are the thin upright shell"
d['coverage']['I-9']+="; one hard corner at (1160, 1110), see the finding"
d['new']=[{"role":"cartographer","cell":"I-9/c1","box":[1152,1102,1170,1116],"ids":["wall-t86d56","wall-te777c"],"severity":"low","category":"design",
"title":"Hard corner where wall-t86d56 and wall-te777c meet",
"text":"The north wall of the east arm has a sharp point at (1160, 1110), while every other bend of the cave is rounded. The wall is two lines that end on each other there, and compose rounds only the corners inside one line (W-01). Right would be one line: put the points of wall-te777c, (1168,1105) (1175,1097) (1175,1088), at the end of wall-t86d56 and take wall-te777c out. The floor's edge stays as it is."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0, map 129/2 (Ghoyu's Reverie)

All 9 cells were looked at. The map is clean: one finding, of severity low.

Unsure of:

- **Tone steps on the two slopes.** The floor changes shade at a visible edge at about (1050, 925) and (875, 1045), about 15 yalm below the main floor. The edge is ragged at the first and upright at the second. I read it as a long ramp going from shade to shade (H-02) and raised nothing. An editor may want it softer.
- **Rock column in the southwest chamber, (926, 1123).** The game map does not draw it. In 3D it is a high, free-standing column of about 15 square yalms, over the 9 of W-08, so I left it in.
- **Shells in the hall.** They are the only things in the cave one could find the way by, but the game map draws none (M-03), so none is asked for.

Tools: `doors` flags _3l2, but the way is open at its true width. `drops` lists 24 places; those I looked into are rims of the door frames, the upright shell in the hall, the slab in the wall of the northwest chamber and the feet of the rock walls. None needs a ledge.
""")
