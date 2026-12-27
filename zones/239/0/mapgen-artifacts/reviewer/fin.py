import json
p='out/review-delta.json'
d=json.load(open(p))
d['summary']="Windurst Walls is complete and reads well: ways, bridges, exits, gold buildings and names are all there. Both of the editor's remarks are carried out: both lakes have the green of ponds, and all labels stand at the given places with every dot well inside its shape. No new findings."
d['remarks']={"decorator:pond-green-water":"followed","decorator:labels-dots-inside":"followed"}
d['coverage']['E-6']+="; the small drop near (670,760) is a rock on the slope, which the game map leaves out too"
d['coverage']['J-9']+="; the drop near (1303,1096) is a small rock on the bank, no ledge"
json.dump(d,open(p,'w'),indent=1)
