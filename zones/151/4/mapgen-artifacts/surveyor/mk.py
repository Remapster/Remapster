import json
t=json.load(open('out/trim.json'))
u,l=t['layers']
u['exclude']=[{"source":"main","box":[241.5,143,254.5,174.4],"h":[50,70.5]}]
l['why']="the corridor under the trap room, the arena's ground with its middle platform, and the passage under the north terrace to the north corridor; the open bridges are on upper"
l['exclude']=[{"source":"main","box":b,"h":[57.3,66]} for b in ([233.4,181,243,187.2],[253,181,262.6,187.2],[238.4,186,244.8,193.6],[251.2,186,257.6,193.6])]
l['ops']=[l['ops'][0],
 {"op":"drop","ids":["0:434","0:435"],"box":[233.4,182,262.6,187.2],"h":[56.5,66],"why":"the east and west bridges: open underneath, one walks below them; upper shows their decks"},
 {"op":"drop","ids":["0:439","0:440","0:441","0:442"],"why":"the two spurs south-east and south-west of the platform with their fire bowls: they stand on arches with ground below; upper shows them"},
 {"op":"notfloor","box":[246.4,174.3,249.6,179.6],"h":[55.5,56.6],"why":"ground data inside the solid north bridge"},
 {"op":"notfloor","box":[228,174.5,233.3,187.2],"h":[55.5,57.2],"why":"ground data inside the solid west ramp and its round end"},
 {"op":"notfloor","box":[262.7,174.5,268,187.2],"h":[55.5,57.2],"why":"ground data inside the solid east ramp and its round end"},
 {"op":"notfloor","box":[244,188.6,252,193.3],"h":[55.5,56.6],"why":"ground data inside the solid steps south of the middle platform"}]
json.dump(t,open('out/trim.json','w'),indent=1)
