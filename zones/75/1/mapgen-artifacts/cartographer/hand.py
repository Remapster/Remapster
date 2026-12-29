import json
H=[]
def add(id,who,text,box,**k): H.append(dict(id=id,**{'for':who},text=text,applies_to={'box':box},**k))
D=['decorator','reviewer']
add('no-exits',D,'The whole map is one piece with no exit: the brief lists none, and the game map closes the south end of the entry corridor. Players come and go by teleporter.',[736,832,1312,1442],meant=True)
add('doorways',D,'All doorways are about 8 px wide in the data (corridor joints too, with or without a door entry), where the game map draws them as wide as the corridor (R-06). Drawn as one line with a gap of 10 px between the line ends, about 7 px clear. In the data each is a short neck 6 to 9 px deep; the line stands on the chamber wall, 3 px from the door point, or on the joint. So svgq doors says "no line" at ten doors, and none is shut.',[736,832,1312,1442])
S=[('west-1',[825,1012,839,1040],'up to the north'),('west-2',[825,1074,839,1102],'up to the north'),('dead-end',[889,1074,903,1102],'down to the north'),('far-west',[761,1203,775,1230],'down to the south'),('south-west',[885,1209,908,1223],'down to the east'),]
for n,b,t in S:
    add('stairs-'+n,['decorator'],f'A real flight of steps, {t}. Box read off the texture map, within about 2 px.',b)
    e=[2048-b[2],b[1],2048-b[0],b[3]]
    add('stairs-'+n+'-east',['decorator'],'A real flight of steps, '+(t.replace('east','west'))+'. Mirror of stairs-'+n+'.',e)
add('stairs-centre',['decorator'],'A real flight of steps, up to the south, from the north chamber to the great hall.',[1017,949,1031,977])
add('stairs-entry',['decorator'],'A real flight of steps, down to the south, in the entry corridor.',[1017,1394,1031,1421])
for n,c in (('north',(1024,896)),('north-west',(832,960)),('north-east',(1216,960))):
    x,y=c
    add('cross-wall-'+n,D,'The cross in this chamber is a screen of two walls about 5 yalms high and 16 yalms long, which people walk round (seen in mg view). The game map leaves it out; it is drawn because it is big (W-08). Its free ends are meant.',[x-15,y-15,x+15,y+15],meant=True)
add('hall-plinths',D,'Left out on purpose, as on the game map: four low plinths with columns and the single pillar in the middle. The decorator may show them as decoration.',[992,1056,1056,1120])
add('single-pillars',D,'Single round pillars about 5.6 px wide are left out, as on the game map: at (768,1152), (896,1152), (1152,1152), (1280,1152), (928,878), (928,914), (1120,878), (1120,914). Such small round things are no walls (W-08).',[764,872,1284,1156])
add('teleporter-base',D,'The teleporter stands on a base 1 yalm high, plain floor in the drawing. It needs its landmark at (1024,1216).',[1008,1200,1040,1232])
add('no-upper-level',['reviewer'],'The brief lists P5 and P6 as upper-level bars that cross the north halls. In mg view they are the cornice round the south end of each hall, 9 yalms above the floor, which nobody reaches; the surveyor says the same in ceilings-removed. Nothing is drawn for them.',[902,925,1146,957])
json.dump(H,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Report: 75/1 Bhaflau Remnants, r0

First round. No remarks and no findings to answer.

## Drawn
- The whole floorplan: chambers, corridors, halls and the entry corridor, as straight built walls on laid floor. The east half mirrors the west half, as in the data.
- Every doorway at its true width, about 8 px, where the game map draws most of them as wide as the corridor (R-06).
- The cross-shaped screens in the north, north-west and north-east chambers. The game map leaves them out, but they are about 16 yalms long and people walk round them (W-08).

## Moved or left out on purpose
- The double walls between the chambers of the west and east rows, 6 px apart, are one line in the middle. Corridors run on to the chamber wall; their narrower ends are left out (W-07).
- The five sealed doors are closed wall. The south end of the entry corridor is closed too, as on the game map.
- No line for the single pillars, the plinths in the great hall and the teleporter's base, as on the game map.
- Nothing is drawn for P5 and P6: they are cornices high above the floor.
- The heights for the floor colours are left as mapgen sets them.

## Unsure
- Whether the editors want the cross-shaped screens, which the game map does not show.
- Whether the pillars and plinths should show. The plinths are up to 1.5 yalms high, over the 1 yalm that people walk up, but the walkable floor runs over them.
- The floor runs from -20 to about 0 yalms, and the preview shows almost no difference in tone. `mg tone` could make it stronger.
''')
