import json
t=json.load(open('out/trim.json'));L=t['layers']
under={"source":"main","box":[275,293,286,303],"h":[-9.6,-6]}
gate=[{"source":"main","box":[254,300,264,303],"h":[-10.5,-7]}]
L[0]['exclude'].append(under)
L[2]['target'].append(under)
L[2]['why']="the three embassies and their back passages under the paving of the gardens, and the underpass east of the quadrangle"
L[2]['ops']=[{"op":"cut","h":-3.5,"why":"the garden paving (0) and the room ceilings (-3) over the embassies (-9)"},
 {"op":"drop","ids":["0:72","0:73","0:74"],"why":"the gate arches over the three embassy doors"}]
json.dump(t,open('out/trim.json','w'),indent=1)
