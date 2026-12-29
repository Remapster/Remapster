import json
p='out/trim.json'; d=json.load(open(p)); o=d['trims'][0]['ops']
o[1]['names'].append('light_kabe'); o[1]['why']="door heads, the lamps on them and the wall brackets beside them, 5 to 26 yalms over the floor: ornaments nobody can reach"
o.insert(1,{"op":"drop","names":["me1_enter01","me1_enter02"],"why":"door heads and wall brackets, all 5 yalms or more over the floor: they hide the edge of the round halls and of the great hall"})
json.dump(d,open(p,'w'),indent=1)
