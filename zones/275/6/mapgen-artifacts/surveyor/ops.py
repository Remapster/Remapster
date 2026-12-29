import json
p='out/trim.json'; d=json.load(open(p)); t=d['trims'][0]
t['target']=[{"source":"main","level":0},{"source":"main","level":1,"box":[222,254.5,226.5,259.8],"h":[159.5,161.2]},{"source":"main","level":1,"box":[238,190.5,242.5,195.8],"h":[149.5,151.2]}]
t['why']="all halls, corridors and the great hall, with the broken floor round the roots in two round halls"
o=t['ops'][:2]
def n(why,box,h): o.append({"op":"notfloor","box":box,"h":h,"why":why})
o.append({"op":"notfloor","names":["me1_wal_obj01","me1_wl_prt02"],"why":"wall ornaments of the great hall, 8 to 18 yalms over its floor"})
w="top of a wall over a door of the great hall, 26 yalms up: nothing is drawn there and nobody gets there"
n(w,[265.8,295.8,270,309],[215.5,216.5]); n(w,[295.8,265.8,309,270],[215.5,216.5])
w="top end of the roots, at the ceiling"
n(w,[222.4,255.7,225.6,259.2],[185.5,186.5]); n(w,[238.4,191.7,241.6,195.2],[175.5,176.5])
w="end of a wall plinth that sticks out behind the wall of the great hall: no way there"
for b,h in [([308.9,267,317.6,269.4],191),([306.6,308.9,308.9,317.6],191),([267.2,308.9,269.4,317.6],191),
            ([290.5,267,296.3,269.4],191),([306.6,290.5,308.9,296.3],191),([267.2,290.5,269.4,296.3],191),
            ([279.6,266,285.5,270.4],181),([266,279.6,270.4,285.5],181)]: n(w,b,[h-.4,h+.4])
t['ops']=o; json.dump(d,open(p,'w'),indent=1)
