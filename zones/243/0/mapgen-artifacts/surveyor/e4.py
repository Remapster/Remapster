import json
t=json.load(open('out/trim.json'));o=t['layers'][2]['ops']
i=[k for k,x in enumerate(o) if x['op']=='notfloor' and 'dammy_01' in x['names']][0]
o[i:i+1]=[{"op":"notfloor","box":b,"h":[-9.2,-7.4],"why":"the bottom of the stand-in box behind the counter of room "+r+": the room's own model has no floor there"} for r,b in (("433",[221.6,293.0,225.5,304.3]),("431",[256.2,321.7,267.5,325.6]),("435",[287.2,276.6,290.5,287.9]))]
json.dump(t,open('out/trim.json','w'),indent=1)
