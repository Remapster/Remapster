import json
heapwhy="ground inside the solid rock heap in the hall: the heap stands on it and the game map draws the heap as an obstacle"
boxes=[[260.4,189.8,262.8,192.2],[262.8,189.5,267.4,192.9],[263.4,187.7,265.8,189.5],[263.2,192.9,266.4,194.6],[266.8,189.6,268,191]]
lift="railing of the zone's lift, alone in the rock with no floor of this map round it"
def m(b,h,l=None):
    d={"source":"main","box":b,"h":h}
    return d
heap={"source":"main","level":1,"box":[259.5,187,269,195.5],"h":[15.5,22]}
t={"format":"remapster-trim/2","trims":[
 {"name":"mine","why":"the tunnels and chambers of the mine, and the lower floor of the mill chamber under the gallery",
  "target":[{"source":"main","level":0},heap],
  "exclude":[m([274,205,287,228],[21.5,45])],
  "ops":[{"op":"cut","above":2,"why":"the rock ceilings, and the gallery over the lower floor of the mill chamber"},
   {"op":"notfloor","names":["mis_main"],"why":"roof and ledges of the refining machine (mill) that stands in the chamber from the lower floor up past the gallery; nobody walks on it"},
   *[{"op":"notfloor","box":b,"h":[14,15.5],"why":heapwhy} for b in boxes],
   {"op":"notfloor","names":["lift_saku"],"why":lift},
   {"op":"drop","names":["lift_saku"],"why":lift}]},
 {"name":"gallery","why":"the same mine with the upper way round the mill, over the lower floor of the chamber, as the game map draws it",
  "target":[{"source":"main","level":0},heap,m([262,204,299,226],[22,37])],
  "exclude":[m([274,205,287,219],[12,21.5]),m([276.5,219,284,224],[12,21.5])],
  "ops":[{"op":"cut","above":2,"why":"the rock ceilings over the tunnels, the hall and the gallery"},
   {"op":"drop","names":["lift_saku"],"why":lift}]}]}
json.dump(t,open('out/trim.json','w'),indent=1)
