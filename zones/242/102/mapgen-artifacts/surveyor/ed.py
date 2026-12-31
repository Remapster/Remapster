import json
p='out/trim.json';t=json.load(open(p))
o=t['trims'][0]['ops'][:1]
def n(b,h,w):o.append({"op":"notfloor","box":b,"h":h,"why":w})
n([140,196,255,423],[17.5,30],"tops of the outer and inner wall; the ramp in this half stays under 16.5")
n([255,392,285,423],[19.5,30],"tops of the walls beside the ramp, which is at 16 to 18.5 here")
n([255,365,340,423],[21.6,30],"tops of the walls beside the ramp, which ends at 21.1")
n([300,196,373,307],[2,30],"wall tops, lintel and root over the ramp down to the basement, which is at 0.5 and lower")
n([325,307,348,328],[1,30],"wall top and lintel in the east; the hall floor is at 0.2")
n([200,176,310,245],[4.4,30],"ledges and roof of the room's front; the floor is at 0.5 and lower")
n([165,331,179,353],[5.3,6.1],"mantel of the west fireplace")
n([333,329,348,352],[3.9,30],"mantel of the east fireplace")
o.append({"op":"notfloor","ids":["0:124","0:125","0:126"],"why":"domed tops of the three wall turrets"})
o.append({"op":"drop","ids":["0:154"],"box":[243,384,269,438],"h":[1.5,8],"why":"vault over the way in; it hides both sides of its floor"})
t['trims'][0]['ops']=o
json.dump(t,open(p,'w'),indent=1)
