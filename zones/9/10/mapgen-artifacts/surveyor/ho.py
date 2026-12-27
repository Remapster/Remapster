import json
p='out/handoff.json'; d=json.load(open(p))
for e in d:
    if e['id']=='past-the-warps-removed':
        e['text']=e['text'].replace("zi9e (992, 928), z09e (1136, 864) and z09g (1136, 928) px","zi9e, z09e and z09g (their places are in the brief's table of exits)")
        assert 'px' not in e['text']
    if e['id']=='corridor-ends-at-warps':
        e['text']+=" The style guide lets a way run on at least 32 px past a passage; note north-rooms-only ranks before it, so any fading stays inside the warp and nothing is drawn past it."
d.append({"id":"laid-floor-one-height","for":["cartographer","decorator","reviewer"],
 "text":"Seen in 3D, floor and walls are laid stone in both rooms and all three corridors: laid floor, built walls, no natural ground. All of it lies between -0.25 and 0.1 yalm, so it has one tone and no drop. There is no hole, pit, water, stair or bridge in the part that is drawn. The half-round shapes in the corridor walls are pillars standing out of the wall.",
 "applies_to":{"box":[241,208,285,239]}})
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False)
