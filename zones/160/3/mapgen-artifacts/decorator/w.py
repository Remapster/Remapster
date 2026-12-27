import json
json.dump([
{"id":"F001","reply":"fixed","text":"Drew the five stones of the ruin and the round pillar on the big block, as landmarks with paper inside: round stones at (819, 1137) and (795, 1166), small squares round (787, 1151) and (820, 1157), the big block round (807, 1161) with its circle. Positions follow the finding, sizes the height map of this map. The drawing of 160/2 is not in my folder, so sizes and line class (rm-s-building) are not compared with it: please check them side by side.","changed":["stone-m1","stone-m2","stone-m3","stone-m4","stone-m4-top","stone-m5"]},
{"id":"F003","reply":"fixed","text":"Drew both lanterns at (906, 949) and (906, 971) as circles of radius 3, rm-f-paper rm-s-decoration.","changed":["lantern-1","lantern-2"]}],
open('out/replies.json','w'),indent=1)
h=[e for e in json.load(open('out/handoff.json')) if e['id']!='small-things-left-out']
h.append({"id":"ruin-sizes","for":["reviewer"],"text":"The ruin in the low hall (F001) is drawn from the finding's positions and this map's heights; the drawing of 160/2 was not in the folder. If its sizes or line class differ, send the attributes of stone-m1 to stone-m5 and stone-m4-top and they will be copied. The west round stone touches the big block, as in the data. The game map draws none of these stones, nor the lanterns (F003). Banners and cloths hang overhead and are left out.","applies_to":{"box":[780,1130,826,1172]}})
json.dump(h,open('out/handoff.json','w'),indent=1)
