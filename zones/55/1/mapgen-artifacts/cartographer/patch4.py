import json
s=open('scratch/build.py').read()
a="src=open('drawing.svg').read()\n"; assert a in s
s=s.replace(a,"wall('southeast-beach',P('1190,1196 1196,1195 1202,1193 1204,1184'),'ledge-ramp-s2')\nsrc=open('drawing.svg').read().split('</defs>')[0]+'</defs>\\n</svg>'\n")
open('scratch/build.py','w').write(s)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='southeast-passage': e['text']="Left open on purpose, against the game map. Two boulders fill the beach here in the zone view of mg view: they are most likely the door _1j2 the brief lists here, so a way that can open (R-07). They have no body in the collision data, while every fixed rock tested has one; the cave's two ends look the same, plugged by rock at the doors _1j7 and _1j8. Whether it opens in a given mission the data here does not say. It needs its passage to 55/2; draw no boulders in it. The ways to 55/2 the brief lists at (1398,1280) and (1405,1258) are water and wreckage beside it."
    if e['id']=='cave-passages': e['text']="Known difference from the game map: the north cave is open north (55/9) and east (55/2). In the zone view a rock plugs each end, at the doors _1j7 and _1j8 of the brief, most likely the doors themselves; the floor and the collision data run through. See southeast-passage."
    if e['id']=='ship': e['text']="The ship is a way between two beaches, so its deck is floor, with the hull as its edge. The lines at the stern are the raised deck, about 3 yalms above the main deck; the side decks beside it are dead ends, closed at the hull. The only way up is the stairs near (1190,1125), in the gap of the lines. Stairs also at the bow deck near (1200,1097) and (1210,1099)."
h+=[{"id":"ship-ramps","for":["decorator","reviewer"],"text":"Rocks that carry the gangways, with a ledge along their steep sides. People climb the north one from the north-west, between the ends of its two ledges near (1186,1046), and the south one from the west and south-west, between its ledges near (1189,1190). Sloping rock, no stairs.","applies_to":{"box":[1172,1040,1212,1200]}},
{"id":"island-rocks","for":["decorator","reviewer"],"text":"The closed outline in the middle of each round island is a rock people walk round, not a hole. The other one is near (932,1182).","applies_to":{"box":[986,852,1006,870]}}]
json.dump(h,open('out/handoff.json','w'),indent=1)
