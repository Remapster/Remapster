import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='north-pier':
        e['for']=['decorator','reviewer']; e['meant']=True
        e['applies_to']={'box':[881,368,1039,692]}
        e['text']="Nobody gets to the pier north of y 692, its two jetties included: a rope on posts closes the avenue there from wall to wall (F006). wall-3 closes the avenue at y 692, x 934 to 976. The pier stays as floor, and its outline wall-td623d has data-unreached, so its lines are paler (F-03). The game map lets the pier fade out near y 640. Its water lies on both sides of the pier."
i=[e['id'] for e in h].index('north-pier')
h.insert(i+1,{"id":"avenue-rope","for":["decorator","reviewer"],"applies_to":{"box":[930,660,980,700]},"text":"Decorator: the stair line stair-avenue-north-6 lies at y 692, under the new wall wall-3: leave it out. The other lines of that flight, y 666 to 692, lie on the side nobody reaches; the flight can stay. Reviewer: the rope is drawn as a wall line, as F006 asks with E-01. E-15, the red-brown bar for a barrier that always closes a way, could fit it too, as the floor goes on behind it. If you prefer the bar, wall-3 loses its run from (934, 692) to (976, 692) and the decorator draws the bar; do not draw both."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
json.dump([{"id":"F006","reply":"fixed","text":"A wall line now closes the avenue from (934, 692) to (976, 692), joined to both walls (wall-3). The run of wall-td623d from (934, 692) round the pier and both jetties to (976, 683) is a piece of its own with data-unreached=\"1\". The runs south of it, now part of wall-3 and wall-4, keep their full strength, and the floor is as it was. I checked the rope in mg view and the pier in stops.png, which has it out of reach; the few bits reachable.geojson has there are slivers at its edges. Handoff north-pier is corrected, and avenue-rope tells the decorator about stair-avenue-north-6. One thing to decide: E-15 (a red-brown bar for a barrier that always closes a way) could also fit the rope. I kept to the wall line you asked for.","changed":["wall-td623d","wall-3","wall-4"]}],open('out/replies.json','w'),indent=2)
