import json
t=json.load(open('out/trim.json'));l=t['layers'][2]
l['target'].append({"source":"main","box":[236,279,302,318],"h":[-10,-7.4]})
l['why']="the lower level: the quadrangle, the three embassies with their back passages under the garden paving, and the underpass east of the quadrangle"
json.dump(t,open('out/trim.json','w'),indent=1)
