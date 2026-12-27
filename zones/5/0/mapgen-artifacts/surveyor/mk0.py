import json
M=lambda box,h=None:({"source":"main","box":box,"h":h} if h else {"source":"main","box":box})
T=[M([256,153,276,190],[60,110]),M([276,153,318.5,190],[60,98.9]),M([318.5,158,326,170],[60,90]),M([318.5,170,326,190]),M([326,158,352,191]),
M([337,200,379,249],[0,33]),M([349,201,366,222],[0,50]),M([337,218,343,226],[0,50]),M([379,238,392,250]),M([362,268,376,288]),
M([322,270,343,284],[-51,-10]),M([322,284,343,316.5],[-51,-22]),M([336.5,312,343,342],[-51,-14]),M([331,337,343,342],[-51,-5]),
M([253,337,285,350]),M([170,276,200,310]),M([257,226,278,254]),M([246,263,268,279]),
M([218,176,229,183],[140,180]),M([229,176,246,191])]
trees=lambda:{"op":"drop","names":["_gar_w13_h"],"why":"the conifers of the lowest field: their crowns hide the floor under them"}
d={"format":"remapster-trim/2","trims":[
{"name":"surface","why":"the open snow fields, as the game map draws them","target":[{"source":"main"}],"exclude":T,"ops":[trees(),{"op":"drop","ids":["0:0","0:799"],"why":"the rock over the way out to Xarcabard, which hides the last piece of it"}]},
{"name":"tunnels","why":"the ice tunnels: under the fields, and through the rock from one field to the next; the game map draws only their mouths","target":T,
"ops":[{"op":"cut","above":3,"why":"the snow fields, rock and tunnel ceilings over the tunnels"}]}]}
json.dump(d,open('out/trim.json','w'),indent=1)
