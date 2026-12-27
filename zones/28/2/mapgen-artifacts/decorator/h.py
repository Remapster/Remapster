import json
p='out/handoff.json';d=json.load(open(p))
d.append({"id":"dark-stubs-south-crossing","for":["cartographer","reviewer"],"text":"On the composed map two dark stubs about 3 px long stick out sideways at (1264, 1357) and (1296, 1357), where the full lines of the upper way (wall-tdc1f6, wall-tb5a47) end on the paler walls of the low way (wall-t07080, wall-414). They do not come from the decor. Ending the full lines a little higher may cure it.","applies_to":{"box":[1258,1350,1302,1364]}})
json.dump(d,open(p,'w'),indent=1)
