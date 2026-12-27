import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The three findings of the zone review are fixed: the basins have the pond colour, and both warp platforms are floor inside an open ledge, true to the height map. The rest of the map is as approved in the last review. Two low blemishes are left, both for compose."
d['changes']=[
{"id":"F002","status":"open","why":"The end of the low way is as before: a hard seam at x 1024 and both walls cut off square."},
{"id":"F005","status":"fixed","why":"All four basins show the greener pond colour, up to their closed outlines; their shapes are the same."},
{"id":"F006","status":"fixed","why":"The four landmark shapes are gone. Plain floor shows on both platforms and their ramps, and nothing lies on them."},
{"id":"F007","status":"fixed","why":"ledge-1 and ledge-2 run round the platforms and along both sides of the ramps, open at the ramp's foot, and lie on the rim in the height map. That they look the same as on 178/5 I cannot see from this folder."}]
d['new']=[{"role":"compose","cell":"H-7/d3","box":[1070,910,1114,946],"ids":["ledge-1"],"severity":"low","category":"design",
"title":"The shadow round the north platform is nearly gone at its south side",
"text":"The shadow at the foot of ledge-1 is clear at the north and west and nearly gone at the south, round (1086, 922). The height map shows the same drop of about 2 yalms on both sides, and the twin platform in the south round room (ledge-2) has an even shadow all round. H-06 asks for a shadow of the same strength along a drop of the same height. Right would be the shadow of ledge-2, mirrored. Also in: I-7."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 after the zone review, 178/15, The Shrine of Ru'Avitau

All 16 cells of this review are looked at. F005, F006 and F007 are fixed. F002 (compose, low) is as it was, and there is one new low finding, also for compose. Nothing sends the map back.

## For the editors, from compose

- F002: the way to The Celestial Nexus stops at x 1024 with a hard seam and walls cut off square, instead of fading out (E-02).
- New: the shadow round the north warp platform is nearly gone at its south side, though the drop is the same all round (H-06). The south platform's shadow is even.

## Question for the editors, still open

**May a line stand across the passage to 178/1, at (1024, 1051)?** The line shows a 12 yalm drop and is on the game map, but it makes the passage look closed, against the letter of E-01. Without it, in an earlier round, the low way seemed to lead level onto the top of the ramp. I find the line better.

## Unsure

- Whether the platforms and basins now look the same as on the other maps of the zone: this folder shows only this map.
""")
