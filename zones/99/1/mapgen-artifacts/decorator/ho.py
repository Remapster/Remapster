import json
p='out/handoff.json';h=json.load(open(p))
for e in h:
    if e['id']=='east-stairs-as-original':
        e['id']='east-stairs-from-original'; e['meant']=True
        e['applies_to']={'box':[1218,984,1276,1000]}
        e['text']="The stairs on the way east to map 99/2, x 1222 to 1272, came in with the changed original and stay. This map's heights agree: the floor climbs evenly from -0.2 yalm at x 1220 to 7.7 at x 1270. The last tread lies 2 px past the top; it is left as in the approved original."
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
