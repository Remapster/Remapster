import json
def e(i,f,b,t,**k): return dict(id=i,**{'for':f},text=t,applies_to={'box':b},**k)
D='decorator';R='reviewer'
h=[
e('ledge-north',[D,R],[1240,748,1270,788],'A drop of 2 yalms across the northern corridor, east side high. People can only jump down, westward. The game map ends the corridor here; the way beyond, stairs and cave to Den of Rancor, is added. A one-way arrow pointing west fits here.',meant=True),
e('ledge-south-west',[D,R],[782,1132,800,1172],'A drop of 2 yalms across the south-western corridor, west side high. People can only jump down, eastward. The game map ends the corridor here; the way beyond to Den of Rancor is added. A one-way arrow pointing east fits here.',meant=True),
e('ledge-altar',[D,R],[610,838,670,862],'Behind the altar the way from the Sacrificial Chamber ends 3 yalms above the floor: people drop in southward and cannot climb back. The line across at y 845 is that drop, not a closed wall. The short line at y 854 is the back edge of the altar platform (1.7 yalms), with steps at both its ends.',meant=True),
e('exits-cut-off',[R],[586,1256,664,1336],'svgq reach calls z4fe, z4fc and z4fi not reachable because of the three one-way drops (ledge-1, ledge-t4a581, ledge-tf9b12). That is so in the game.',meant=True),
e('two-ways-west',[D,R],[1088,1262,1200,1298],'Two ways lie exactly over each other: the lower corridor into the hall (floor 0) and the upper passage from the gallery to map 159/4 (9 yalms). Their side walls coincide, so nothing is dashed. The upper one is on floor-L1 up to its cut at x 1088, and no context floor is drawn there because it would cover the lower corridor. The passage to 159/4 needs its own mark or label here. The jambs drawn at x 1144 are those of the upper door _mf9; those of the lower door _mf1 (x 1155) lie hidden under it and are left out as crumbs.',meant=True),
e('gallery',[D,R],[1164,1210,1301,1350],'Two galleries at 8.5 yalms, each with two curved stairs down to the hall floor. The game map does not show them. The stairs are open at their feet and run from there to about y 1255 and y 1305. The dashed line at x 1299 to 1301 is the lower hall wall under the eastern gallery: the hall floor has no way out there.'),
e('garden-pond-floor',[D,R],[838,977,924,1071],'The garden floor has a gap for the pond (water at -2). The pond fills all between the island and the wall; the shore line is the decorator\'s. The game map shows plain ground.'),
e('stairs-seen',[D],[600,620,1430,1300],'Stairs, left as plain floor: north exit (1139-1165, y 648-690); northern corridor (x 1040-1075 and the bend down to y 819); (x 1302-1326) and (x 1357-1421 round the bend to y 819), then (1395-1421, y 845-909); long hall east (x 1229-1293, y 874-909); altar room (627-653, y 904-914 and y 938-948), beside the platform (614-628 and 652-666, y 854-863), and its way north (627-653, y 753-819); apse (597-608, y 1005-1012 and 1036-1043); south-western corridor (x 723-746) and (618-653, y 1229-1293).'),
e('caves',[R],[584,712,662,784],'The four cave ends are natural ground and go on far past their zone lines. Only a short piece past each line is drawn, in context. All context here is marked as not covered: the whole map lies under a roof, and the game map draws its exit with solid sides.'),
e('left-out',[R],[866,1212,952,1310],'Left out on purpose, all over the map: wall pillars and corner columns, rubble, free pillars of the hall, the altar, and the low kitchen counters.'),
]
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Map 159/2, round r0, cartographer

No remarks and no findings were given.

## Drawn
- All walls from the traced lines, straightened and joined; pillars, columns and rubble left out.
- The eight cells and the inner chamber of the square corridor as rooms, open at their doors. Every other door is an opening of true width between jambs.
- Added to the game map: garden, inner chamber doorway, the ways beyond the two rubble drops, the caves, the altar room's way north, the gallery, the passages to 159/1 and 159/4.
- Ledges at the three one-way drops, the altar platform, the apse platform and the gallery's edges.

## Meant
- Three exits (z4fc, z4fe, z4fi) are cut off by a drop people can only jump down. `svgq reach` names them.
- The upper passage west of the hall lies exactly over the lower corridor. It is drawn as upper floor, with no floor past its cut.
- The lower door _mf1 has no jambs, as they are hidden under the upper passage.

## Unsure
- Whether two ways one above the other west of the hall read clearly without a label.
- Whether the cells should be rooms: the brief lists no rooms, but each lies behind its own door.
- The dashed line of the lower hall wall across the eastern gallery passage could be taken for a closing.
- The garden is laid floor all over, though moss grows on parts of it.
- The small niche north of the kitchen (883-909, 1216-1229) is walkable in the data, but the game map does not show it.
''')
for i,b,l in(('exit-z4fc',[1360,900,1390,935],'ledge-t4a581'),('exit-z4fi',[590,735,625,760],'ledge-tf9b12')):
    h.append(e(i,[R],b,f'svgq reach calls this exit not reachable because of the one-way drop {l}. That is so in the game.',meant=True))
json.dump(h,open('out/handoff.json','w'),indent=1)
