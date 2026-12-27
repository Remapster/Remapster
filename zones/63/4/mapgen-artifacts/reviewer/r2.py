import json
s="way past the passage at %s open, its sides now solid and fading like the others; clean"
d={"format":"remapster-review-delta/1",
"summary":"All tunnels, caves, the causeway and the seven passages are there and open. All seven ways past now have solid, fading sides, and the two rock pillars stand free in the lava lake. Nothing new was found.",
"remarks":{},
"coverage":{
"F-6":s%"(832, 800)",
"G-6":"north end cave closed, neck at _1rx open, side walls meet the way past without a gap; clean",
"H-6":"tunnel bend unchanged but for the hand-drawn waver of the line; clean",
"I-6":"end cave closed, outline fits; clean",
"F-7":"west end cave closed, outline fits; clean",
"G-7":"four-way junction open on all sides; clean",
"H-7":"round cave, lava pit filled up to its line, path runs round it; clean",
"I-7":"T-junction open, necks at _jr0 and _jr1 open though svgq doors flags them; clean",
"J-7":s%"(1248, 896)",
"F-8":"way past the passage at (800, 1024) unchanged, solid and fading, now like the other six; clean",
"G-8":"pillar-west and the west part of pillar-east free in the lava, outlines follow the texture, causeway open; clean",
"H-8":"pillar-east fits the texture and keeps clear of the shore, neck at _1rz open; clean",
"I-8":"wide junction fits, walls run on into the passage south; clean",
"F-9":"west tunnel and loop fit; clean",
"G-9":"south end of pillar-west closed and clear of the walls, tunnel and lava pit fit; clean",
"H-9":s%"(1056, 1152)",
"I-9":s%"(1120, 1088)",
"F-10":"way past the passage at (736, 1280) solid and fading, both lava pits fit; clean",
"G-10":"neck at _1ry open though svgq doors flags it, cave and branch south fit; clean",
"F-11":s%"(832, 1376)",
"G-11":"bend to the passage open at the cut, no gap to the way past; clean"},
"new":[],
"changes":[
{"id":"F001","status":"accepted","why":"All seven ways past look alike now, which was the fault. They are solid where this finding asked for dashes; F003 wants them solid to match the other maps of the zone, and one look across the zone counts for more (Z-01)."},
{"id":"F002","status":"fixed","why":"Both rocks are free in the lava, each with a closed outline that follows its foot in the texture map, clear of the shore and the causeway. The match with 63/2 cannot be seen from here."},
{"id":"F003","status":"fixed","why":"floor-3, floor-4, floor-6, floor-7 and floor-8 have solid sides that fade out, as floor-2 and floor-5 do. The other maps cannot be seen from here."}]}
json.dump(d,open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Review r0 after the zone review, map 63/4 (Lebros Cavern)

All 21 cells looked at again. F002 and F003 are fixed, F001 is accepted, nothing new.

## Unsure

- Passage sides: E-02 asks for dashes where rock lies over the way, and rock lies over these tunnels. They are solid now, to match the other maps of the zone (F003). If the editors want E-02 by the letter, it should change on all maps of the zone at once.
- Match with the other maps: only this map is here, so whether the pillars look like those on 63/2, and the passages like those on 63/3, 63/5, 63/8 and 63/9, is for the zone review.
- Lava: the style guide names no class for it. `rm-f-canopy`, a darker ochre, keeps to M-04 and reads well.
- Lava pits: the data has an invisible floor across each of the six pits, so people may be able to walk over them. Not checked in the game.

## Checked and fine

- `svgq.py doors` flags the necks _1rx, _1ry, _1rz, _jr0 and _jr1. They are open at their true width.
- The drops with no line are as in the last review: the data's cuts at passages and small bumps along the walls. The tallest, 3.3 yalm at (1108, 980), was judged from the height map, not in 3D.
""")
