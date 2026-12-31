import json
p='out/trim.json'; t=json.load(open('trim.json')); u=t['trims'][0]
def ex(b,h): return {"source":"main","box":b,"h":h}
u['exclude']=[ex([227,163.5,269,205],[50,59]), ex([241,163.5,255,179],[50,61.5]), ex([245.5,211,250.5,219],[50,66])]
u['ops']+= [{"op":"keep","ids":["0:963","0:968","0:969"],"why":"the middle platform and the two ramps of the arena: the cut tears holes in their steep sides"},
 {"op":"notfloor","box":[220,160,276,205],"h":[74.5,90],"why":"nobody reaches these in the arena: tops of the rock blocks on the north terrace, 5 yalm straight up from its floor at 72, ledges in the steep ring wall, and the back rims and spikes of the side houses"}]
t['trims'].append({"name":"lower","why":"the ground of the arena at 56 yalm, with the ways the upper trim hides: the corridor under the north terrace, the way under the trap room to the foot of its shaft, and the ground under the bridges and side houses",
 "target":[{"source":"main","box":[246,143,250,174],"h":[50,66]},{"source":"main","level":0,"box":[227,143,269,219],"h":[50,61.5]}],
 "ops":[{"op":"cut","above":3,"why":"ceilings of the corridors, the ring wall and the trap room"},
 {"op":"drop","ids":["0:293"],"why":"the north terrace over the corridor at 56 to 60 yalm"},
 {"op":"drop","ids":["0:965","0:966","0:970","0:971"],"why":"the bridges and side platforms of the arena, over its ground"},
 {"op":"drop","ids":["0:968","0:969"],"why":"the ramps to the terrace, over the arena's ground; the upper trim shows them"},
 {"op":"drop","ids":["0:955","0:956","0:957","0:958","0:959","0:960"],"why":"the six side houses, over the arena's ground"},
 {"op":"drop","ids":["0:228"],"why":"the floor of the trap room, over the shaft and the lower way"}]})
json.dump(t,open(p,'w'),indent=1)
u['ops'].append({"op":"drop","names":["ky_pt23"],"why":"the 17 rock cones outside the arena's ring wall: the cut leaves loose rings of them, and no floor is near"})
u['why']="the whole map from above: the entrance corridor, the cross halls and their four rooms, the trap room at 72 yalm, and the arena with its terrace, ramps, bridges, platforms and corridors"
json.dump(t,open(p,'w'),indent=1)
h=json.load(open('out/handoff.json'))
h=[x for x in h if x['id'] not in('arena-in-no-map','one-trim')]
for x in h:
    if x['id']=='trap-door':
        x['text']="The dark rectangle in the northern room is the closed trap door _2r8, level with the raised floor at 72.8 yalm. The walkable data has a hole there; draw plain floor. Below it the lower trim shows the foot of the shaft and the corridor to the arena, at 55.8 yalm (ways-below)."
C=["cartographer","reviewer"]; A=["cartographer","decorator","reviewer"]
h+=[
{"id":"two-trims","for":A,"text":"The arena is in this map's data now (remark arena-in-data), so the map has two trims. upper: the halls and rooms as before, and the arena from above. lower: the arena's ground at 56 yalm and the ways that upper hides. South of the trap room upper's picture is unchanged. Take heights and drops of the terrace, ramps, bridges, middle platform and side platforms from upper, those of the ground and the lower ways from lower."},
{"id":"ways-below","for":A,"applies_to":{"box":[227,143,269,219]},"text":"What lower shows and upper hides: 1) the corridor under the north terrace, x 246 to 250, y 164 to 174, floor 56 to 59 yalm under the terrace at 72, with the door _2r9 at its south end; 2) the corridor from the arena under the trap room to the foot of the shaft, x 246 to 250, y 212 to 218.5, floor 55.8 under 72.8; 3) the open ground at 56 under the two long bridges to the middle platform (about y 184) and under the two side platforms at (241, 190) and (255, 190). In 3D the bridges stand on pillars and one can see right through under them."},
{"id":"solid-in-lower","for":C,"applies_to":{"box":[227,163,269,205]},"text":"In lower the ground also runs on under the six side houses (tops at 72.5 to 75.4) and the two ramps to the terrace. These are solid down to the ground, seen in 3D: nobody walks there, so draw no way under them. The ragged edge of the ground there, the broken arcs of the ring wall and the traced lines along both are no walls. Take the ring wall, houses and ramps from upper. The white round hole in the middle is the solid middle platform."},
{"id":"arena-tops-not-floor","for":A,"applies_to":{"box":[227,160,269,205]},"text":"Marked as no floor in the arena, all above 74.5 yalm: the tops of the rock blocks at the north end of the terrace, 5 yalm straight up from its floor (their outline still shows in upper), ledges in the ring wall, and spikes and back rims of the side houses. The flat tops of the side houses at about 73 stay in the picture; I saw no way up to them. The rock cones outside the ring wall are taken away: no floor is there, and the game map draws none of them."},
{"id":"north-drop","for":A,"applies_to":{"box":[246,143,250,150]},"text":"The north corridor climbs to about 61.8 yalm at y 147 and drops there to 55.8, the level of the passage to 99/2: 6 yalm. Both trims show it, and upper has a traced line across it."}]
json.dump(h,open('out/handoff.json','w'),indent=2)
