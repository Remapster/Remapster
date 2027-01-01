import json
f='out/handoff.json'; h=[e for e in json.load(open(f)) if e['id'] not in('dips-dry','low-drops','burrows-closed')]
h+=[
{"id":"burrows-closed","for":["reviewer"],"applies_to":{"box":[852,832,1192,1088]},"text":"The small dark holes in the rock (two in the north bay, two at each of the three ponds in the ways, five on the low hall) are left out on purpose: the walls run past their mouths, as on the game map."},
{"id":"pond-north-east","for":["decorator","reviewer"],"applies_to":{"box":[1162,902,1182,932]},"text":"The dip at (1172, 918) is a pond now (W-12, ticket-2026-12-31): the floor data has deep water there. The floor is cut out from wall to wall, so bare paper shows until the decorator fills it with the pond colour: polygon 1163,909 1163,924 1165,928 1171,930 1177,931 1180,922 1176,913 1174,907 1175,903 1170,906. Its two shores across the way are drawn here, light, as wall-3 (west) and wall-4 (east); it needs no second edge. The way to the passage at (1184, 896) leads over it and stays open: no wall and no barrier there."},
{"id":"ponds-west","for":["decorator","reviewer"],"applies_to":{"box":[866,1036,926,1076]},"meant":True,"text":"The dips at (916, 1044) and (876, 1064) are ponds now (W-12, ticket-2026-12-31), each from wall to wall. Bare paper shows until the decorator fills them with the pond colour: polygons 915,1039 921,1043 924,1048 923,1054 917,1055 913,1048 910,1043 and 876,1056 879,1063 882,1068 878,1072 877,1074 870,1067 868,1062 870,1059. Their shores across the way are drawn here, light, as wall-5 to wall-8; they need no second edge. The way leads over both and stays open. The floor between them is no island: people get to it over the ponds."},
{"id":"low-drops","for":["reviewer"],"applies_to":{"box":[856,832,1216,1216]},"text":"The drops that measure.py still lists are short pieces, up to 2.3 yalm, on boulders and on scree along the walls and slopes. People walk round them and the game map has none, so they have no ledge. The mound at (1085, 1034) has one, ledge-1, open to the north where people walk up; both its free ends are meant."}]
json.dump(h,open(f,'w'),indent=2)
json.dump([{"id":"F001","reply":"fixed","text":"The mound has one open ledge, ledge-1, along its rock face at the points the finding gives, open to the north, where the height map shows a smooth slope. The other short drops stay without a line.","changed":["ledge-1"]}],open('out/replies.json','w'),indent=2)
open('out/report.md','w').write('''# Everbloom Hollow, map 86/9, round r0 of the regeneration ticket

## Remarks and findings
- ticket-2026-12-31, first part, and F001: the mound in the low hall has its ledge, ledge-1, at the points given. It follows the rock in the height map and the 3D view, and is open to the north.
- ticket-2026-12-31, second part: the brief's table Hollows with water has deep water at all three dips, so all three are ponds now. I cut them out of the floor for the decorator to fill. Each reaches from wall to wall, so its shores are light lines and the way over it stays open. The walls have not moved.

## Left as it was
- Everything else: the walls, the eight passages, door _2em and the pond in the low hall.
- Short drops up to 2.3 yalm on boulders and scree have no line.

## Unsure
- Most points the table gives for the hollows lie in the small burrows beside the dips or at their mouths, not in the middle of a dip. I read each dip and its burrows as one hollow. If only the burrows hold deep water, the three dips have to be dry floor again.
- The ponds' outlines follow the dark ground in the picture from above and the gaps in the floor data. They are good to about 2 px.
- W-12 asks for one closed wall line round a pond. Here it would shut the ways, so I used the light shore line of S-04.
- The floor data leaves the dips out. That people can cross them is from the ticket and the game map, not from the data.
''')
