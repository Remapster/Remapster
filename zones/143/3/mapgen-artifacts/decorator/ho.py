import json
h=json.load(open('out/handoff.json'))
h.append({"id":"zeruhn-label-by-hand","for":["reviewer"],"applies_to":{"box":[1008,1056,1096,1270]},"text":"exit.zeruhn-mines is an editor's (by_hand) and stays as it is. svgq.py reports that its dot at (1052, 1062) lies on the platform's wall wall-t7155c, not on clear floor (N-11), and that the grid line y 1216 runs through the top of its text box (N-05). Only an editor can change it."})
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
