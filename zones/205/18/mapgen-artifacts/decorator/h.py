import json
p='out/handoff.json'; h=json.load(open(p,encoding='utf-8'))
h.append({"id":"drop-into-crater-arrow","for":["reviewer"],"text":"The red one-way arrow at the crater's mouth is what drop-into-crater asks for (E-09). It crosses the edge at (1026, 1020), points south, and is at 0.65 size. The head lies past the faded end of the way, inside the pale crater, on purpose: that is the level people drop to, on map 205/16. This map's own data ends at y 960; the 3D view of the whole zone shows the lip near y 1025, read by eye.","applies_to":{"box":[1004,1004,1050,1046]}})
open(p,'w',encoding='utf-8').write(json.dumps(h,indent=2,ensure_ascii=False)+'\n')
