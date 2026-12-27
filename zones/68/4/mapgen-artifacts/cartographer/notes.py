import json
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='mound-ledge': e['text']='Two open lines mark the two steep banks of the mound of earth, each about 2 yalm high: the outer one round its foot, the inner one round its top. The outer one ends in the open in the east on purpose, where the ground rises gently to the lower shelf; the inner one ends in the open in the south-west, where the bank flattens.'
    if e['id']=='columns-left-out': e.update(id='pillars',text='The five small closed outlines are stone pillars from floor to roof, with the floor taken out. They are no holes or pits. The game map does not draw them; they match the other maps of the zone. The upper pieces of the brief, roots and ceiling rock, stay without a line.')
h.append({"id":"tone-flat","for":["reviewer"],"text":"The tone heights are set (lowest -37, main floor -8.8), but compose still lays one plain tone over the whole floor, so the way down in the south-east and the one to 68/5 look level. See the reply to F001.","applies_to":{"box":[1092,1096,1142,1148]}})
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([
{"id":"F003","reply":"fixed","text":"The five pillars are closed rm-s-wall outlines of 8 to 10 px, placed on the rings of the height map, with the floor taken out under each. The thin posts stay out.","changed":["wall-1","wall-2","wall-3","wall-4","wall-5","floor-1"]},
{"id":"F001","reply":"partly","text":"I set the lowest height to -37 and the main floor to -8.8. mg tone uses -38.8 for the lowest, as it keeps 30 yalm on each side, and one step below the main floor is now 7.5 yalm. The tone in the preview does not change: compose writes a single tone shape (tone.L0.b0) over the whole floor, and the tunnel is #eac883 at about -9, -28 and -34 yalm alike. As a test I made the tunnel a floor piece of its own; the tone stayed the same, so I took that back. The heights stay set. The rest is for compose. The way down to 68/5 has no height tone either.","changed":[]},
{"id":"F002","reply":"fixed","text":"The upper bank has its line, ledge-2, from the wall at (1072, 1059) round the north to an open end at (1054, 1066). It keeps about 11 to 15 px from ledge-1, and the two read well together in the preview. The wall got one point at (1072, 1059), so that the line ends on it.","changed":["ledge-2","wall-t96a97"]}
],open('out/replies.json','w'),indent=1)
