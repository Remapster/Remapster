import json
p='out/handoff.json'
h=json.load(open(p))
for e in h:
    if e['id']=='lift-label':
        e['applies_to']={'box':[967,967,1081,1140]}
        e['text']='The label Elevator (E-10) is not on the game\'s map. It stands in the hall south of the shaft, with a line to the shaft, as E-10 asks for a lift in a dark shaft. The leader check reports that the line ends on no floor and crosses three lines (the edges of the balcony and the wall of the hall). That cannot be avoided from this hall.'
    if e['id']=='no-water-or-landmarks':
        e['text']='The game\'s map shows no water, no landmarks and no room names here, so none are drawn. The additions are the stairs, the label Elevator and the two one-way doorways.'
h+=[{'id':'one-way-north-bar-on-wall','for':['reviewer'],'text':'The red bar at (965,864) lies on a closed wall line, and decor-check reports it. Remark one-way-north-room asks for exactly that: the wall has no gap there, and people only come in through it, from 9/7. The game\'s map shows no doorway.','applies_to':{'box':[956,844,1008,884]}},
{'id':'one-way-south-bar','for':['reviewer'],'text':'The doorway at (1030,1184) has a red bar and a small arrow pointing east, by remark one-way-south-rooms. The wall keeps its gap under the bar. The arrow belongs to the doorway, not to the square hole east of it, which has none (W-11).','applies_to':{'box':[1000,1160,1064,1208]}}]
json.dump(h,open(p,'w'),indent=2)
