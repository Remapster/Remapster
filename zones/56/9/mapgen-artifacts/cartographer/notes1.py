import json
json.dump([
{"id":"F001","reply":"fixed","text":"The three rocks are drawn as closed natural outlines at the places you name, and floor-1 is cut out inside them. My first drawing took them for clutter of the west hall.","changed":["floor-1","wall-69","wall-70","wall-71"]},
{"id":"F002","reply":"fixed","text":"wall-65 now ends at x 720, 9 px from the cave wall, and the opening shows in the preview. The line of the east deck, wall-67, was as close to its wall, so it is shortened to x 752 in the same way.","changed":["wall-65","wall-67"]},
{"id":"F004","reply":"fixed","text":"The three boulders have small closed outlines, and floor-1 is cut out inside them. Boulders of about the same size and height stand in the two halls without an outline, for example at (1262, 934), (1186, 935), (878, 1182), (882, 1140), (938, 1172) and (796, 992). No finding names them, so I left them; say if they are wanted too.","changed":["floor-1","wall-72","wall-73","wall-74"]}],open('out/replies.json','w'),indent=1)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='storehouse-decks': e['text']="Two wooden decks at 19 with floor at 15 under them. The stairs lie between the two south lines of each: x 717 to 728 and x 744 to 755, y 1056 to 1064. The gap between the upper of these lines and the cave wall is the way from the stairs to the deck. The decorator can draw the steps there."
h=[e for e in h if e['id']!='hall-boulders']+[{"id":"hall-boulders","for":["reviewer"],"text":"The boulders of the chamber in I-7 have an outline since F004. Others of about that size in the two halls have none, for example at (1262, 934), (1186, 935), (878, 1182), (882, 1140), (938, 1172) and (796, 992).","applies_to":{"box":[772,836,1280,1216]}}]
json.dump(h,open('out/handoff.json','w'),indent=1)
r=open('out/report.md').read()
r+="""
# Round r1

- F001: the three standing rocks of the chamber in G-8 are drawn, with the floor cut out inside.
- F002: the west deck of the storehouse is open to its stairs; the line of the east deck is shortened to match.
- F004: the three boulders of the chamber in I-7 have an outline, with the floor cut out inside.
- Unsure: boulders of about the same size stand in the two halls without an outline. They are left as they were, as no finding names them; the handoff lists examples.
"""
open('out/report.md','w').write(r)
