import json
t=json.load(open('out/trim.json'));L=t['layers']
L[0]['ops'][1:1]=[{"op":"cut","h":2.5,"box":[235,135,277,153.5],"why":"the roof and wall tops of the palace's north block, over the hall (-2) and rooms 440 and 441"},
 {"op":"cut","h":4.8,"box":[250,200,262,219],"why":"the edge of the gallery landing (5) at the head of the palace stairs"},
 {"op":"drop","names":["_ju_w06_h"],"why":"the garden trees, whose crowns lie over the planted beds"}]
L[2]['ops']+=[{"op":"notfloor","names":["dammy_%02d"%i for i in (1,2,3,4,5,6,8,9,10,11)],"why":"the bottoms of the stand-in boxes behind the counters: the room itself has no floor there"},
 {"op":"notfloor","names":["mon"],"h":[-3.9,-3.3],"why":"the tops of the three gate arches, closed in under the paving"},
 {"op":"notfloor","names":["gete01"],"h":[-2.9,-2.1],"why":"the beams of the three small gates round the quadrangle"}]
json.dump(t,open('out/trim.json','w'),indent=1)
