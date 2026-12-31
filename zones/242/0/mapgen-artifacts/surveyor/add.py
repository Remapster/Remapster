import json
t=json.load(open('out/trim.json')); o=t['trims'][0]['ops']
o.insert(3,{"op":"drop","ids":["0:2"],"box":[180,178,256,205],"h":[-28,5],"why":"the same overhang in the north-west, clear of the stairs' parapet"})
o+=[
 {"op":"notfloor","ids":["0:1"],"h":[-28,-24.9],"why":"ledges on the overhang that is dropped"},
 {"op":"notfloor","ids":["0:63"],"box":[237,414,293,423],"h":[-10.6,-9.3],"why":"the moulding on the outer wall of the stairs, 4 yalms over the steps, south"},
 {"op":"notfloor","ids":["0:63"],"box":[322,373,349,400],"h":[-5.3,-4.5],"why":"the same moulding, south-east"},
 {"op":"notfloor","ids":["0:63"],"box":[363,306,371,344],"h":[-1,-0.3],"why":"the same moulding, east"},
 {"op":"notfloor","ids":["0:0"],"box":[173,386,222,418],"h":[-15.4,-14.6],"why":"the same moulding, south-west"}]
json.dump(t,open('out/trim.json','w'),indent=1)
