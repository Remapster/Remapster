import json
t=json.load(open('out/trim.json'))
W="back of the tunnel's rock ceiling, which nobody walks on; the floor of this stretch lies at "
B=[([239.5,217.5,268,252],-31.0,"-37 to -32"),
([258.5,252,269.5,263],-28.8,"-34 to -30, the west shelf of the cave included"),
([257.5,263,269.5,276],-29.0,"-34 to -30"),
([253.5,263,257.5,276],-25.5,"-31 to -27"),
([249,263,253.5,274],-18.0,"-28 to -21"),
([245,263,249,269.5],-12.9,"-22 to -13"),
([240,263,245,271],-9.5,"-16 to -12"),
([240,271,249,273],-8.2,"-13 to -10"),
([240,273,250.5,276.5],-4.2,"-10 to -5"),
([244,276.5,268.5,292.5],-0.8,"-5 to -1")]
t['trims'][0]['ops']=[t['trims'][0]['ops'][0]]+[{"op":"notfloor","box":b,"h":[h,15],"why":W+f} for b,h,f in B]
json.dump(t,open('out/trim.json','w'),indent=1)
