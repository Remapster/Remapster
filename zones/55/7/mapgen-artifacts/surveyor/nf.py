import json
p='out/trim.json'; d=json.load(open(p)); t=d['trims'][0]
t['target']=[{"source":"main"}]
t['ops']=[o for o in t['ops'] if o['op']!='notfloor']
R=[([197.2,294.2,204,301.3],'south-west pair, lower rock'),([204.3,287.5,211.3,293],'south-west pair, upper rock'),
([241.5,221.5,249,228],'north pair, west rock'),([251.5,221.3,257,228.6],'north pair, east rock'),
([308.7,199.5,313.8,204],'north-east pair, west rock'),([316,202.8,324,210.7],'north-east pair, east rock'),
([236.6,273,243.7,281],'middle pair, north rock'),([237.5,284.2,244.8,289],'middle pair, south rock'),
([288.8,244.8,293.9,250.8],'single rock in I-8'),([273,220.7,276.7,225.5],'single rock in I-7'),([201,274,206,279.4],'single rock in F-9'),
([308.6,235.4,313.4,240.5],'single rock in J-7'),([218.6,270.5,223.8,275.2],'rock pillar in G-9')]
for b,w in R: t['ops'].append({"op":"notfloor","box":b,"h":[-2,30],"why":w+": its top, which nobody reaches, and the ground buried in it"})
json.dump(d,open(p,'w'),indent=1)
