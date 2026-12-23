import json
t=json.load(open('out/trim.json'));L=t['layers']
keep={"op":"keep","names":["en_tou1","en_tou2","en_tou3","en_wa01","en_wa02","en_wa03","en_wa04"]+["tuuro%02d"%i for i in range(1,12)],"why":"the outer ring, the arc and the free-standing towers and bridges round the gardens: the game's map draws them and they hide no floor"}
shell={"op":"drop","names":["dammy_%02d"%i for i in range(1,12) if i!=7],"why":"black stand-in boxes round each room: they cover the room's own floor"}
for l in L: l['ops'].append(keep)
L[0]['ops'].append(shell);L[2]['ops'].append(shell)
o=L[2]['ops']; o[1:2]=[{"op":"cut","h":-6,"box":b,"why":"the gate arch and door head over the way into the embassy of "+n} for b,n in [([234.6,292,240.1,300],"San d'Oria"),([255,307,263.2,312.5],"Bastok"),([272.7,280.8,278.2,288.8],"Windurst")]]
json.dump(t,open('out/trim.json','w'),indent=1)
