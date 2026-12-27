import json
p='out/review-delta.json'; d=json.load(open(p))
d['new']=[{"role":"decorator","cell":"G-9/a3","box":[832,1108,944,1272],"ids":["climb.west","climb.east"],"severity":"medium","category":"design",
"title":"Two-headed red arrows at the two climbing walls",
"text":"climb.west and climb.east use the stencil rm-two-way. Its own title in style/stencils/two-way.svg says it is for the geysers of Dangruf Wadi, nowhere else, and E-09 has a red arrow only for a drop or gate that works one way. They are also the strongest thing on the map, and their light border pales the middle of ledge-tc9130 and ledge-1. The brief already lists a climbing marker beside each wall, (879, 1142) and (942, 1217), and markers are not part of the drawing (N-02). Right: the two uses climb.west and climb.east are gone; both ledges stay as they are, in full ink from wall to wall. Also in: G-10."}]
d['summary']="The caves, their five exits and three pools match the game map and the data; the walls join and every way is open. One fault: the two climbing walls carry a two-headed arrow that is reserved for another zone."
json.dump(d,open(p,'w'),indent=1)
