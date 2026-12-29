import json
t=json.load(open('out/trim.json')); o=t['trims'][0]['ops']; cut=o.pop()
o.append({"op":"notfloor","box":[249.5,222.7,255.3,228.2],"h":[165.5,166.6],"why":"top of the corner block west of the ramp's foot, 6 yalms over the hall floor"})
o.append({"op":"notfloor","box":[270.7,222.7,276.5,228.2],"h":[165.5,166.6],"why":"top of the corner block east of the ramp's foot, 6 yalms over the hall floor"})
w="end of the wall's plinth that runs on behind the hall's wall; nobody can stand there and the game map does not draw it"
for b,h in [([249.8,185,252.6,189.2],(170.5,171.5)),([273.6,185,276.4,189.2],(170.5,171.5)),
 ([249.8,208.2,252.6,212.8],(170.5,171.5)),([273.6,208.2,276.4,212.8],(170.5,171.5)),
 ([241,233,249.9,236],(160.5,162.3)),([276.1,233,278.5,236],(160.5,162.3)),
 ([193,257.8,201.9,260.5],(160.5,161.5)),([225.3,256,228.3,258],(160.5,161.5)),
 ([201.8,284.1,204.6,293],(160.5,161.5)),([225.3,284.1,228.3,293],(160.5,161.5))]:
    o.append({"op":"notfloor","box":b,"h":list(h),"why":w})
o.append(cut)
json.dump(t,open('out/trim.json','w'),indent=1)
