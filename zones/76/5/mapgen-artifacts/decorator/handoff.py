import json
p='out/handoff.json'
h=[e for e in json.load(open(p)) if e['id']!='labels-empty']
for e in h:
    if e['id']=='no-one-way-at-ledge':
        e['text']="The ledge at y 1180 between the platform (4 to 4.5 yalms) and the terrace round the pit (-0.5) has no red one-way arrow on purpose: the cartographer's remark terrace-unreached says it was tried in the game, and nobody gets down to the terrace or up from it. stops.geojson agrees: an unseen wall along the ledge stops people both ways (unseen.0.0db3ed6a)."
    if e['id']=='debris-left-out':
        e['text']="The debris on the terrace round the pit is left out on purpose: the game map draws none, and nobody can reach the terrace."
h.append({"applies_to":{"box":[671,1052,1384,1080]},"for":["reviewer"],"id":"teleporter-names","text":"The only labels are the two names Alzadaal Undersea Ruins, placed by mg from exits.json beside the west and the east hall, one for each teleporter that leads there. The game map prints no name. The platforms in the north hall and in the arena have no name on purpose: exits.json has no way to another zone there."})
json.dump(h,open(p,'w'),indent=2); open(p,'a').write('\n')
