import json
def e(i,to,t,b=None,**k):
    d={"id":i,"for":to,"text":t,**k}
    if b: d["applies_to"]={"box":b}
    return d
D,V=["decorator"],["decorator","reviewer"]
L=[e("two-halves",V,"The north and south halves do not join on this map; the game map shows them apart too. This is the south half.",[680,1070,1366,1470],meant=True),
e("two-halves-north",V,"The north half, apart from the south half on purpose. People walk through its gates, so it is street and no room, though the brief lists it as floor behind a door.",[680,578,1366,980],meant=True)]
for n,b in (("nw",[790,916,857,985]),("ne",[1191,807,1258,876]),("sw",[790,1063,857,1132]),("se",[1191,1172,1258,1241])):
    L.append(e("channel-"+n,V,"Side channel, bed 3.2 yalms below the hall, water in the data and grey on the game map. The closed line is its edge, with no floor inside: the decorator's water goes there. The rim in the hall is a drop. The far end is closed on purpose: a honeycomb wall stands there, and the game map closes it too.",b))
for n,b in (("nw",[758,598,810,650]),("ne",[1238,598,1290,650]),("sw",[758,1398,810,1450]),("se",[1238,1398,1290,1450])):
    L.append(e("warp-"+n,V,"Round warp platform, 2.5 yalms over the hall, with a ledge round it. The two short lines are the side walls of its stair, open at the foot on purpose. Decorator: the stair goes between them, across the climb towards the platform.",b))
L.append(e("smooth-walls",["reviewer"],"The wall pillars (about 2 to 2.5 yalms deep and 3 wide, so over the limit of W-07) and the zigzag of the corridor walls are left out on purpose: the game map draws plain circles and straight corridors. Corridors are drawn 9.4 yalms wide, the middle of the zigzag. The eight gates are 7 yalms wide in frames about 8 yalms wide; the difference is too small to draw, so no line narrows the corridor there."))
L.append(e("lock-shrines",V,"The eight 1 x 1 yalm doors of the brief are standing stones in the halls, no openings. Nothing is drawn for them, as on the game map."))
json.dump(L,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# The Shrine of Ru'Avitau, map 178/3, round r0

There were no remarks and no findings.

## Drawn
- Two halves, north and south, each five round halls joined by four corridors. The south half mirrors the north, as in the data.
- Four side channels, each one closed line with no floor inside. The traced lines missed the rim in the hall and some sides; these follow the picture of the channel at (824, 952), mirrored.
- Four round warp platforms as upper floor, with a ledge and the two side walls of the stair.

## Changed or left out on purpose
- Wall pillars (about 2 to 2.5 yalms deep, 3 wide, over the limit of W-07) and the zigzag of the corridor walls: plain circles and straight lines, as on the game map.
- Gates and standing stones: no line. The gates are openings, and the halls are street, not rooms.
- The far ends of the channels are closed: a honeycomb wall stands there. The short piece of bed behind it is left out.

## Unsure
- Whether the channels are really water. The data says so and the game map is grey there, but the brief's table says it shows none.
- Whether the wall pillars should show after all.
- The preview still draws the hall circles with faint facets; the drawing has true arcs.
- The gates are about 1 yalm narrower on each side than the corridor as drawn. I left that out as too small to read.
''')
