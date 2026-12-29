import json
H=[]
def h(i,t,box=None,who=('decorator','reviewer'),meant=False):
    e={'id':i,'for':list(who),'text':t}
    if box: e['applies_to']={'box':box}
    if meant: e['meant']=True
    H.append(e)
rv=('reviewer',)
h('terraces','The land is flat terraces about 20 yalms apart. Each cliff is one line at its middle height, taken from the height map rather than from the broken traced lines, so the ids are new. Lines at half opacity are cliffs beyond the walked floor; the game map draws them, so they stay.')
for k,(b,n) in enumerate([([945,930,1015,955],'80 down to 60'),([1075,995,1145,1018],'40 down to 20'),([865,1045,890,1112],'100 down to 80'),([964,1108,985,1176],'60 down to 40'),([1075,1158,1145,1180],'20 down to 0')],1):
    h(f'ramp-{k}',f'A ramp cut into the terrace, {n} yalms. Its two side lines end in the open where the ramp reaches the upper terrace; people walk through. A slope without steps.',b)
h('ledge-north-plateau','Terrace at 20 yalms that nobody reaches, drawn whole as floor. The brief lists its western part as floor nobody walks.',[1170,804,1372,985],meant=True)
h('ledge-west','Ledge at 100 yalms that nobody reaches. The brief lists it from y 865; the drawing starts it at y 904, where it is narrow. North of that it is one with the high ground, which stays out. Its floor ends there without a line.',[861,904,892,938],meant=True)
h('ledge-tower-2','Ledge at 40 yalms that nobody reaches, ended at its narrow place in the east without a line. The brief also lists the piece north of it, about (1112, 822) to (1133, 850); that is left out.',[1092,851,1143,890],meant=True)
h('ledge-south-west','Ledge at 40 yalms that nobody reaches. The brief lists it to y 1376; the drawing ends it at y 1318, where it is narrow, without a line.',[880,1284,910,1319],meant=True)
h('ledge-south-west-2','Ledge at 40 yalms that nobody reaches, between two cliffs.',[886,1252,951,1276],meant=True)
for k,(b,e,m) in enumerate([([743,880,761,925],'south',[749,881,755,885]),([1095,880,1113,925],'south',None),([999,1040,1017,1085],'south',None),([1200,1031,1245,1049],'east',None),([848,1191,893,1209],'east',None),([1063,1283,1081,1328],'north',[1070,1324,1075,1328])],1):
    h(f'tower-{k}',f'Stone tower, a landmark the game map draws in white. Drawn: its round room, open to the {e} (entrance) and to the stairs, and the flight under the snow as a covered way. The snow above the flight is walked too (level 1 in the data); it has no piece of its own, as that would hide the way. Stairs lead down inside. A tower drawn over the room should leave the entrance clear.',b)
    if m: h(f'tower-{k}-end','The last bit of the covered flight lies under the cliff edge, so the cliff line crosses it.',m,rv,True)
h('gate-north','Two gate posts of black spires stand here on the floor, at the door _3s1. Not drawn; a landmark helps.',[898,824,924,840])
h('gate-south','Two gate posts of black spires stand here on the floor, at the door _3s0. Not drawn; a landmark helps.',[1092,1337,1114,1351])
h('black-spires','The black structures on the snow and the front of the black fort at (1330, 1250) are left out as walls; the floor runs on under them. They are landmarks.')
h('blocked-ways','The game map shows a way going on at both places, but a steep bank blocks it in the data, so a line closes the floor: north-east at (1267, 850) and south-west at (814, 1331). The way beyond has paler lines.')
h('tunnel','The game map draws no tunnel, only the cliff and the arrow. The covered way is from the data: open to y 1424, dashed after. The cliff above it has a gap as wide as the tunnel at y 1455, so that no line crosses the way.',[1032,1418,1080,1590])
h('coast-ends','North of y 856 and south of y 1312 the data has no shore; the coast there follows the game map.',[1384,560,1470,1455])
h('data-ends','The game map draws more cliffs north and west of the data. They are left out; far cliff lines end where the data ends.')
h('small-drops','Left out: curved snow drifts about 4 yalms high and 10 long in the east, boulders, and the shafts at (908, 1158), (1062, 940) and (979, 1233), where the cliff line runs on.',who=rv)
json.dump(H,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Beaucedine Glacier [S], map 136/0, round r0

First drawing. There were no remarks and no findings.

## Done
- The land is terraces about 20 yalms apart. Every cliff between them is one simplified line from the height map, and the floor ends exactly on it.
- Five ramps are open between their two side lines.
- Three pits are marked as pits.
- Six stone towers have a round room and a covered flight.
- The way to Xarcabard [S] runs as far as the data and the game map have it. The tunnel to Batallia Downs [S] is a covered way.
- Cliffs beyond the walked floor have paler lines.

## On purpose
- Lines of my own replace the traced ones, which were broken at many places. `diff --traced` therefore lists many traced ids as dropped.
- The way ends at a steep bank at (1267, 850) and (814, 1331), though the game map shows both going on.
- Three ledges in the brief's table of floor nobody walks are drawn shorter than listed: (864, 865), (881, 1289) and (1082, 825). They run into high ground that stays out.
- Snow drifts, boulders, black structures and gate posts have no lines.
- The snow over the tower flights (level 1 in the brief) has no piece of its own, so that the covered ways show.

## Unsure
- Whether those three ledges should be drawn at all. Their floor ends without a line, and the end of the western one shows as a straight edge.
- Whether the shafts at (908, 1158), (1062, 940) and (979, 1233) are drops people can use. They are not drawn.
- The coast north of y 856 and south of y 1312 is from the game map only.
- Whether the snow drifts, about 4 yalms high, need ledges.
''')
