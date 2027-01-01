import json
p='out/handoff.json'; d=json.load(open(p))
i=[k for k,e in enumerate(d) if e['id']=='dips-plain'][0]
d[i:i+1]=[
 {"id":"pond-north-east-filled","for":["reviewer"],"applies_to":{"box":[1160,900,1184,934]},
  "text":"The dip at (1172, 918) is filled with the pond colour (ticket-2026-12-31, W-12), from wall to wall, up to the cartographer's light shores wall-3 and wall-4. The game map draws plain floor there; the brief's table Hollows with water has deep water, and the walkable floor leaves the dip out. The way to the passage at (1184, 896) leads over the pond and is open: no second edge and no barrier, on purpose."},
 {"id":"ponds-west-filled","for":["reviewer"],"applies_to":{"box":[866,1036,926,1076]},
  "text":"The dips at (916, 1044) and (876, 1064) are filled the same way (ticket-2026-12-31, W-12), between the light shores wall-5 to wall-8. The way leads over both and is open. Two of the three points the brief's table gives for these hollows, (906, 1037) and (886, 1075), lie in the small burrows beside the dips, where nothing is drawn; the third, (921, 1052), and the gaps in the walkable floor are in the dips themselves."},
 {"id":"mound-no-arrow","for":["reviewer"],"applies_to":{"box":[1074,1026,1093,1042]},
  "text":"ledge-1 at the mound has no red arrow on purpose: people walk round and up again from the north in the same hall (E-09)."}]
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
