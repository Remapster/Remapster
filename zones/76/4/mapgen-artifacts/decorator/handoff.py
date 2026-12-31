import json
p='out/handoff.json'
h=json.load(open(p))
for e in h:
    if e['id']=='platforms-drawn':
        e['text']=("The three teleporter platforms are the stencil teleporter-aht-urhgan at 20 px instead of its own 24 px, as the remark platform-stencil asks; "
        "the smaller size is meant. Middles: (832, 928), (1216, 928) and (1024, 1056). The game map leaves them out. The blue-grey disc is the stencil's own fill, not water. "
        "Boxes of the other two: (1206, 918) to (1226, 938) and (1014, 1046) to (1034, 1066).")
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
