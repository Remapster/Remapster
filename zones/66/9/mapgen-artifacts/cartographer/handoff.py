import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='cave-steps':
        e['applies_to']['box']=[715,650,1126,1006]
        e['text']="The low platforms at the walls of four cave rooms, near 1112,662; 1114,804; 870,988 and 730,922, rise 1.6 to 2 yalms, mostly in two steps of about 0.8 yalm that people walk up. No line is drawn. The tall drops reported at 727,922 are furniture."
h.append({"id":"winding-way-ledges","for":["decorator","reviewer"],"applies_to":{"box":[980,1096,1070,1142]},
"text":"Remark winding-way-ledges-h9: two short ledges, ledge-172 and ledge-173, in the bends of the cave way. The ground falls about 2 to 4 yalms there, to the north at the first and to the south at the second. Each starts at the wall and ends free on purpose, where the drop goes over into the slope people walk; the way round it is open. People can walk back up by that slope, so no red arrow seems needed (E-09)."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
