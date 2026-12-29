import json
p='out/handoff.json'; h=json.load(open(p))
h=[e for e in h if e['id']!='corner-nubs']
h.append({"id":"corner-nubs","for":["cartographer"],"text":"Low: at (1117, 867) and (931, 1181) two walls end on the same corner, and their square ends stick out 1 to 2 px past it. One line running round the corner would be clean.","applies_to":{"box":[1112,862,1122,872]}})
json.dump(h,open(p,'w'),indent=1)
json.load(open('out/labels.json')); print(len(h),'entries ok')
