import json
p='out/handoff.json'
h=json.load(open(p,encoding='utf-8'))
h[0]['text']=("The red one-way arrow at ledge-1 is meant: the way from the north-east ends at a lip 6 to 8 yalms over the floor of the middle chamber. "
"That people can jump down and not climb back is read from the heights, not tested in the game. The game map draws no arrow. "
"It is at 0.7 of its full size; its light border pales the ledge where it crosses.")
h.insert(1,{"id":"tunnel-step-arrow-drawn","for":["reviewer"],"applies_to":{"box":[1350,1072,1392,1100]},
"text":"The small red arrow one-way-2 across ledge-2 is asked for by the remark tunnel-step-arrow: at 0.3, the smallest size, from the high floor in the west down to the east. The game map draws no arrow and no step there. About 3 px of floor stay free between its head and the wall behind the step."})
json.dump(h,open(p,'w',encoding='utf-8'),indent=2,ensure_ascii=False)
