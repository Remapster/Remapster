import json
json.dump([
 {"id":"F002","reply":"fixed","text":"The two cross lines are gone from lift-north and lift-south. Both have the label Elevator, type building, east of the hall with a leader to the middle of the platform, as the hall is narrower than the word at that size. Each leader crosses its own platform's outline and the hall's wall, which N-11 allows. 93/2 is not in my folder, so I matched the finding's words, not its drawing.","changed":["lift-north","lift-south","lift.north","lift.south"]},
 {"id":"F001","reply":"fixed","text":"Checked in 3D: a roof on posts, open to the north. The paper fill is gone and the outline is open along y 1037; the back and the short sides stay.","changed":["shelter"]}
],open('out/replies.json','w'),indent=1)
h=[e for e in json.load(open('out/handoff.json')) if e['id'] not in('lifts-without-label','no-labels')]
h.append({"id":"only-lift-labels","for":["reviewer"],"text":"The two Elevator labels are the only ones: the game map prints no name but the title, the brief lists no exits to other zones, and passages get no label (E-04). svgq.py leaders counts two lines crossed by each leader: the platform's own outline and the hall's wall, as N-11 allows.","applies_to":{"box":[1062,915,1272,1042]}})
json.dump(h,open('out/handoff.json','w'),indent=1)
