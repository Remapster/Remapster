import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The leftover gully in J-10 and J-11 is gone, and nothing else in the drawing changed. The map now matches this zone at every place where it differs from the original. Only the tone seams on Thousandfall Ridge are left, which are for compose."
d['changes']=[c for c in d['changes'] if c['id']!='F002']+[{"id":"F002","status":"open","why":"The picture is the same as in r0: the dark strip at (787,1070) on flat floor and the straight seams at x=757 and y=1172 are still there. The floor of the ridge was not changed, and it is for compose and the editors."}]
json.dump(d,open(p,'w'),indent=1)
