import json
nf=lambda box,h,why:{"op":"notfloor","box":box,"h":h,"why":why}
ops=[
 {"op":"cut","above":4,"why":"the cave roofs, the rock shell round the arena and the plateau on top of it"},
 {"op":"keep","ids":["0:187","0:188","0:189","0:192","0:193","0:196","0:198","0:180"],"why":"the boulder that stands in the arena, and the floating islands and rocks in the air east of the ledge: they hide no floor and stay whole as scenery"},
 {"op":"drop","ids":["0:190","0:191","0:177","0:179","0:178","0:186"],"why":"boulders that hang in the air over the arena and the ledge: what a cut leaves of them would look like rocks on the ground"},
 {"op":"drop","ids":["0:194","0:195","0:197","0:199"],"why":"tree crowns on the floating islands, which hide their outline"},
 nf([165,210,335,302],[22,36],"the plateau on top of the rock shell, 32 yalms over the arena, with its rocks: a hilltop nobody can reach (H-03, F-05)"),
 nf([343,215,415,292],[-6,16],"floating islands and rocks past the end of the ledge, across open air: nobody can reach them (F-05)"),
 nf([215,246,259,287],[6.5,24],"tops of the boulders that hang over the arena"),
 nf([200,239,211,255],[1,12.5],"the faces and top of the boulder that stands in the arena"),
 nf([105,222,162,250],[6.5,14],"the outer slope of the cave's roof, 8 yalms over its floor: nobody gets onto it"),
 nf([281,241,301,252],[3.5,9],"tops of the boulders that hang over the ledge"),
]
json.dump({"format":"remapster-trim/2","trims":[{"name":"arena","why":"the whole walked ground: the west cave, the way east, the arena in the rock and the lower ledge at its east end",
"target":[{"source":"main"}],"ops":ops}]},open("out/trim.json","w"),indent=1)
