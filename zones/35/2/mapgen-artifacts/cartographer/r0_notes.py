import json
h=json.load(open('out/handoff.json'))
new=[]
for e in h:
    if e['id']=='open-shafts':
        e['text']="The two long brown shapes in the long halls (wall-146 at H-7, wall-147 at H-10) are open shafts, marked as pits. The ground lies 16 yalms down and the views of maps 0, 1 and 3 show no floor there."
        e['applies_to']={"box":[1015,879,1033,1297]}
        new.append(e)
        new.append({"id":"light-shafts","for":["decorator","reviewer"],
          "text":"The six openings in the middle of the round halls (wall-9, wall-18, wall-27, wall-36, wall-45, wall-148) are light shafts and have the colour of the land outside on purpose, by the remark light-shafts-not-brown. They have an outline, no floor and no fill, and are no pits. In the one of the main building (wall-148) a ramp leads from the south rim up to a round platform; both are floor.",
          "applies_to":{"box":[494,558,1554,1554]}})
    else: new.append(e)
json.dump(new,open('out/handoff.json','w'),indent=1,ensure_ascii=False)
