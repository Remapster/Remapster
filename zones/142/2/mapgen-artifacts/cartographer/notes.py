import json
h=json.load(open('out/handoff.json')); d={e['id']:e for e in h}
W=['decorator','reviewer']
c=d.pop('side-tunnels-closed')
c['text']="Five side tunnels that no path reaches are floor behind the cave's wall line, which runs on across each mouth where the ground rises 1 to 2 yalms: round (968,700), (1168,824), (1008,950), (1274,956) and (956,1080). Their own walls are marked data-unreached, so they come out paler (F-03). The game map leaves them out."
boxes={'north':[953,678,982,724],'centre':[1152,809,1188,840],'centre-west':[987,937,1024,966],'east':[1258,934,1287,980],'south-west':[934,1066,978,1096]}
d['rocks-and-pillars']['text']="No hole or pit is on this map, so no outline has data-hole or data-pit. Two rock pillars, (876,921) and (1127,980), are gaps in the floor inside a wall line. Four low rocks nobody can climb, about 2 yalms high, are floor inside a ledge: (1040,744), (1129,930), (1044,1002) and (1239,1043); a rock drawn there would explain them. Two pillars of about 5 square yalms, (920,871) and (1064,921), have no line, by W-08; the hump at (1004,816) has none either. The game map draws none of the nine."
d['exit-ways']['text']="The walls stop at the zone lines of the three exits. Past them there is floor in context only, as far as the game map draws the way; compose dashes its sides, as rock lies over it. The data has floor beyond: the west tunnel to x 640, the north-east tunnel to x 1420, and the straight tunnel and green chamber in the south-east. It is left out on purpose, because the game map draws none of it. What svgq drops lists past the exits is this."
out=list(d.values())+[c]
for k,b in boxes.items(): out.append({'id':'closed-'+k,'for':W,'meant':True,'text':'A side tunnel no path reaches: an island on purpose, see side-tunnels-closed.','applies_to':{'box':b}})
json.dump(out,open('out/handoff.json','w'),indent=1)
json.dump([{'id':'F001','reply':'fixed','text':'wall-t7fcc5 is now an uneven, roundish outline of eight points on the edge of the hole in the texture map, (870, 915) to (882, 927), with no flat foot. The gap in floor-1 has the same points. The other pillar, wall-t7b0e0, and the rocks ledge-t10658 and ledge-t7fd9f had corners from the tracing too and were redrawn the same way.','changed':['wall-t7fcc5','floor-1','wall-t7b0e0','ledge-t10658','ledge-t7fd9f']}],open('out/replies.json','w'),indent=1)
open('out/report.md','w').write('''# Yughott Grotto, 142/2: cartographer, r0

A run for the regeneration ticket: bring the drawing to the style guide of today. There were no remarks and one finding.

**F001, fixed.** The pillar at (876, 921) is roundish and uneven, on the edge of the hole in the texture map.

**Changed for the style guide.**
- Walls: the other pillar and two of the low rocks had the same corners from the tracing; they are redrawn on the edge of the rock (W-01). The styles in the file are those of today's tokens.
- Side tunnels: the five that nobody reaches have paler lines (F-03).
- Exits: the west way runs 8 px further, to where the game map lets it fade. The end of the south way is cut at a slant, to get rid of a stray dash across it (E-02).
- Holes and pits: there are none. Each gap in the floor is a rock pillar, so nothing has a mark (W-11, W-12).
- Floors: all natural ground, as before.

**Left as it was.** The cave walls, the six side tunnels people can walk into, the rocks at (1044, 1002) and (1239, 1043), and what lies past the exits. Two pillars of about 5 square yalms and one hump have no line (W-08).

**Checks.** `lint` finds nothing and all exits are reached. The drops without a line that `svgq drops` lists were looked at by their positions: they lie past the exits, or beside a line already drawn. Labels are the decorator's.

**Unsure.**
- The ways past the exits have dashed sides, as compose judges that rock lies over them. The whole cave lies under rock, and the game map draws these sides like its other walls. `data-covered="no"` would make them solid.
- Whether the editors want the eleven side tunnels, which the game map does not have.
- Whether the four low rocks need their ledges.
''')
