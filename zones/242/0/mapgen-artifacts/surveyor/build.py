import json
t=json.load(open('out/trim.json')); b=t['trims'][0]
b['ops']=[
 {"op":"cut","above":3,"why":"the ceiling of the hall and of the stairs around it"},
 {"op":"keep","ids":["0:60","0:61","0:62","0:64","0:65"],"why":"the steps of the winding stairs: the cut took their inner edge, as it lies next to the deep hall"},
 {"op":"drop","ids":["0:1"],"h":[-28,5],"why":"the outer wall's overhang in the north-east, which hides the edge of the terrace and its planters"},
 {"op":"notfloor","ids":["0:1","0:2"],"h":[-21.65,-21.25],"why":"the cornice 8.5 yalms over the terrace"},
 {"op":"notfloor","ids":["0:4","0:5","0:6","0:7"],"why":"ledges on the ceiling and upper wall"},
 {"op":"notfloor","ids":["0:123","0:127","0:128","0:129","0:130","0:131","0:132"],"why":"the great forked root and the six brick mounds"},
 {"op":"notfloor","ids":["0:63"],"box":[262,374,316,398],"h":[-9.5,-5.3],"why":"the top of the parapet on the inner side of the stairs, south-east"},
 {"op":"notfloor","ids":["0:63"],"box":[322,307,348,368],"h":[-4.5,-0.4],"why":"the top of the same parapet, east"},
 {"op":"notfloor","ids":["0:0"],"box":[212,384,250,398],"h":[-16.1,-13.2],"why":"the top of the same parapet, south-west"}]
json.dump(t,open('out/trim.json','w'),indent=1)
