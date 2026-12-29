import json
d=json.load(open('out/trim.json'))
t=d['trims'][0]
W="door heads and wall brackets in the round room%s, 7 yalm or more over the floor at %s; the op on their names leaves the slanted rims"
R=[([160,304.5,175,319],150,""),([240,257,254,303],160,"s"),([272,257,286,303],170,"s"),([288,241,302,255],180,""),([304,161,318,175],200,""),([224,193,238,207],170,"")]
t['ops'][2:2]=[{"op":"notfloor","box":b,"h":[f+6,f+17],"why":W%(s,f)} for b,f,s in R]
json.dump(d,open('out/trim.json','w'),indent=1)
