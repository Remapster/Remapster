import json
p='out/review-delta.json'; d=json.load(open(p))
d['new']=[f for f in d['new'] if f['title']!="The bank beside the ramp to Zeruhn Mines has no line"]
d['new'].append({"role":"cartographer","cell":"D-7/d3","box":[528,896,558,940],"ids":["wall-t986b7","floor-7"],"severity":"medium","category":"missing",
"title":"The bank beside the ramp to Zeruhn Mines has no line",
"text":"The ground before the mine (about 8.2 yalm) falls to the ramp beside it over a steep dark rock bank: 7.8 to 4.9 at y 908, 7.8 to 3.9 at y 916, 7.8 to 2.9 at y 926 (measure.py profile, trim street), each within 2 yalm. The texture shows the rock, the walkable floor has gaps along it, and the game map draws a line there. The map shows one open floor, so a player would think they can step across. Right (W-05): one natural line along the bank, about 538,906 to 544,917 to 548,927, joining wall-t986b7 near 554,934. Leave the ground north of about y 902 open: there the bank is low and people walk round it onto the ramp."})
json.dump(d,open(p,'w'),indent=1)
