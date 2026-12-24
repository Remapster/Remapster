import json
d=json.load(open('out/trim.json')); s,l=d['trims']
s['target']=[{"source":"main"},{"source":"sub"}]
s['exclude']=[{"source":x} for x in("sa460","sa461","sa463","sa466")]+[
 {"source":"main","box":[249,299,263,319],"h":[-7,-4]},
 {"source":"main","box":[249,255,256.5,262.5],"h":[-7,-2]},
 {"source":"main","box":[225,297,232.5,304],"h":[-7,-2]},
 {"source":"main","box":[260,249,274,262.5],"h":[-1,4.4]},
 {"source":"main","box":[231,305,243,323],"h":[-1,4.4]},
 {"source":"main","box":[217,326,228,338],"h":[-1,4.4]}]
ops=[o for o in s['ops'] if o['op'] in('cut','keep') and 'residential' not in o['why']]
ops[-1]['why']="east part of the central tower's ring, which the game map draws; the part over the street is cut, as it hides floor"
drop466={"op":"drop","box":[222,335,242,355],"h":[5.7,14],"why":"the Merchant's House, which merchants-house leaves out"}
ledge={"op":"notfloor","box":[254,207,273,231],"h":[5,7.2],"why":"the cornice over the front of the Chamber of Commerce and Industry"}
canopy={"op":"notfloor","box":[214,324,224,336],"h":[3.4,6.3],"ids":["@CANOPY"],"why":"the tops of the red canopies over the market stalls"}
s['ops']=ops+[{"op":"drop","box":[248,298,274,329],"h":[-8,3],"why":"the passage and the shop at -5.5 beside and under Gems by Kshama; the lower trim shows them"},ledge]
s['why']="the street, the walkway and bridges over it, and the shops at street and walkway height"
l['exclude']=[{"source":"main","level":1},{"source":"main","box":[205,248,275,360],"h":[4.4,15]}]+[{"source":x} for x in("sa458","sa459","sa466")]
l['ops']=[l['ops'][0],{"op":"cut","box":[205,248,280,349],"h":5.5,"why":"the walkway at 6, which hides the shop fronts and the street under it; the street trim shows it"}]
json.dump(d,open('out/trim.json','w'),indent=1)
