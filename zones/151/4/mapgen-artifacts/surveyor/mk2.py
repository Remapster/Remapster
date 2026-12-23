import json
t=json.load(open('out/trim.json'))
o=t['layers'][1]['ops']
o[3]['box']=[246.4,172.4,249.6,179.6]
for b,s in (([237,171.9,239.4,174.4],'west'),([240,170.4,242,172.9],'west'),([256.6,171.9,259,174.4],'east'),([254,170.4,256,172.9],'east')):
    o.append({"op":"notfloor","box":b,"h":[55.5,56.6],"why":f"ground data inside a solid buttress of the north-{s} ramp"})
json.dump(t,open('out/trim.json','w'),indent=1)
