import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='new-things-left-out':
        e['applies_to']={'box':[1230,390,1350,1140]}
        e['text']="Left out on purpose: the watchtower at J-9 (1258, 1118), whose symbol would hide the road to Bastok Markets [S]; the beastmen's tower at J-3 (1335, 409), where the way is too narrow for a symbol. On the whole map barricades, lanterns and palisade pieces are left out, all too small. The other listed places with only plants or rocks gone stay as in the original."
h.append({"id":"closings-clear","for":["reviewer"],"applies_to":{"box":[532,736,1008,1572]},
"text":"Behind the three closings at E-7, E-11 and H-11 (E-11 of the style guide, #350) the decor and the labels have nothing: no stairs, landmark, road, name or arrow. That holds for the beastmen's hut at (576, 809) too. The label Grauberg [S] stands on the plain paper north-east of the palisade at E-7 and names the exit at F-7, not the land left out. No building has a name on this map (N-15); the house at E-9 and the fort at D-10 are shapes only."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
