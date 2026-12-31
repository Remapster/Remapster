import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='islet-drop-inferred':
        e['text']="The red arrow at ledge-t1ce37 rests on the height map and on stops.geojson, where the simulated walker drops west and finds no way back. It was not tried in the game. The arrow at the new ledge-38 further west was (remark drop-arrow-f6)."
h.append({"id":"bush-spread","for":["reviewer"],"applies_to":{"box":[840,880,1480,1560]},"text":"compose places the bushes, and any change to an outline scatters all of them anew. The outlines of thicket-m-1, thicket-m-2 and thicket-m-17 were moved by up to 9 px so that every thicket has a bush and none touches the name Mamool Ja Training Grounds. Bushes that stand off the middle of their outline come from compose."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
