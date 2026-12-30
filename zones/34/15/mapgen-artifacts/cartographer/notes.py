import json
p='out/handoff.json';h=json.load(open(p))
i=next(k for k,x in enumerate(h) if x['id']=='wells-pit')
h[i]={"id":"light-shafts","for":["decorator","reviewer"],"text":"The four-lobed middle of each of the five square rooms (wall-10, wall-20, wall-30, wall-40, wall-50) is a light shaft: a closed line with no floor, no pit mark and no fill, in the colour of the land outside (cartographer:light-shafts-not-brown, W-12). This is meant; add no fill or tone. It takes the place of the earlier note wells-pit."}
h.append({"id":"hexagon-floor","for":["decorator","reviewer"],"text":"The five hexagon rooms are plain floor on purpose. In the data people reach only the ramp from the corridor and the ring in the middle, about 2.4 yalms up; round them lies a sloping collar behind rails, out of reach, and the ring is open over a shaft. The game map draws one plain room, so the rails and the collar have no line. The remark light-shafts-not-brown names only the round halls, so these rooms stay as they were. The 23 drops that svgq.py finish names are all here."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
