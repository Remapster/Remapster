import json
d={"format":"remapster-review-delta/1",
"summary":"The corner bridges, the dashed ways past the passages, the eight-sided hut and seven conifers are drawn, and the ways stay clear. All four open findings are fixed as far as this map alone can show; their likeness to the other maps is for the zone review.",
"remarks":{},
"coverage":{
"G-6":"Both corner bridges cross the gully at their measured places; the ledge and the way past them stay open.",
"H-6":"tree-4 stands clear of the ledge and the plank bridge; wall and dead-end tunnel as before.",
"I-6":"Two corner bridges added, and the way to 66/8 is dashed and fades out. Clean.",
"J-6":"The way to 66/6 is dashed and fades out. Clean.",
"F-7":"Two corner bridges at the west end, tree-1 clear of the hollow's ledges. Clean.",
"G-7":"The hut has its eight-sided deck and long six-sided top as in 3D, and wall-4 meets it on both sides; the ramp stays free.",
"H-7":"tree-2, tree-4 and tree-5 touch no bank and no bridge; the rest as before.",
"I-7":"Pond and cave as before, tree-5 on its true spot in the court. Clean.",
"G-8":"Two corner bridges added at the tunnel's corner; tunnel unchanged. Clean.",
"H-8":"Four corner bridges added; tree-3 stands between the two banks and touches neither.",
"I-8":"Two corner bridges added, and the way to 66/4 is dashed and fades out. Clean.",
"F-9":"South-west tunnel unchanged and clean.",
"G-9":"Four corner bridges added; tree-6 is clear of the hollows. The tip of tree-7 stands below the tunnel mouth, which still reads as open, and the ramp is free.",
"H-9":"Four corner bridges added; tunnel and south-east cave unchanged. Clean.",
"F-10":"The way to 66/1 is dashed and fades out. Clean."},
"new":[],
"changes":[
{"id":"F003","status":"fixed","why":"All 22 bridges are there at the listed places, as light laid floor with the gully's two sides short and faint under them, and none closes the way."},
{"id":"F004","status":"fixed","why":"floor-1, floor-7, floor-8 and floor-13 now have dashed sides that fade out."},
{"id":"F005","status":"fixed","why":"hut has eight sides and hut-roof is the long six-sided top; the 3D view from above shows both shapes so."},
{"id":"F006","status":"fixed","why":"Seven conifers stand for the seven trunks; I saw three of the trunks in 3D, tree-1, tree-4 and tree-7. They are moved by up to 24 px to keep clear of the lines, and L-06 allows no smaller symbol, so that is right."}]}
json.dump(d,open('out/review-delta.json','w'),indent=1)
r=open('out/report.md').read()
a=r.index('- **The pool.**'); h=r.index('- **The hut'); s=r.index('- **The terrace strip')
r="""# Review r0 after the zone review, map 66/3 (Mamool Ja Training Grounds)

F003 to F006 are fixed: 22 corner bridges, dashed ways past the four passages, the hut with its true corners, and seven conifers. All 15 cells looked at, no new finding, nothing open.

## Unsure

- **Likeness to the other maps.** My folder shows only this map. Whether the bridges look as on 66/4, the hut as on 66/7 and the trees as on 66/9 is for the zone review to compare.
- **The trees.** Six of the seven stand beside their trunk, tree-4 the farthest (24 px), as the symbol is large for these courts. The tip of tree-7 stands just below the mouth of the tunnel in G-9; the mouth still reads as open.
- **The corner bridges.** They have no edge line towards the rock. A gap of 2 to 4 px lies there, too narrow for one.
"""+r[a:h]+"- **The hut (G-7/b1).** The game map does not draw it. Its long upper storey over the terrace is left out, because people walk under it.\n"+r[s:]
open('out/report.md','w').write(r)
