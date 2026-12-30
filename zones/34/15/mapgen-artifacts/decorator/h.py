import json
p='out/handoff.json'; d=json.load(open(p))
for e in d:
    if e['id']=='hexagon-ring':
        e['for']=['reviewer']
        e['text']="Each of the five hexagon rooms has a ring in its middle, drawn as on map 34/16 (F001). The game map does not draw it. It stands over an open shaft, and its paper fill has the colour of the land outside, like the light shafts of the round halls. The floor round it stays plain, as the cartographer's hexagon-floor says. The climb from the corridor to the ring, about 2.4 yalms, has no lines across it in the texture: it is a ramp and has no treads (F-08). The drops of stops.geojson are all in these rooms, at the shaft, so none has a red arrow (E-09)."
    if e['id']=='well-pillars':
        e['text']="The four-lobed light shafts in the round halls have no fill or tone from me, as cartographer:light-shafts-not-brown asks. Four pillars stand at the corners of each shaft, and a low block about 1 yalm high stands at the end of many alcoves. The game map draws none of them, so they are left out."
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
