import json
D=['decorator','reviewer']
h=[]
def a(i,f,t,b=None,meant=False):
    e={'id':i,'for':f,'text':t}
    if b:e['applies_to']={'box':b}
    if meant:e['meant']=True
    h.append(e)
a('whole-map-island',['reviewer'],'The brief gives no exit with a place on the wall: people come and go by the lifts. So the halls, corridors and lifts are one closed piece, with no opening outwards.',[704,724,1344,1270],True)
for s,dx in(('west',0),('east',320)):
    a(f'wall-feet-{s}',D,'The four sloping wall feet round the south half of the shaft are ground nobody reaches, by the brief. They are cut off, not raised, so they are drawn as floor with pale walls (F-03). The two feet at the corridor have full lines.',[770+dx,1196,958+dx,1322],True)
    a(f'lift-{s}',D,'The round platform is ring and disc in one, joined to the corridor by the bridge between the two rails. The pictures show the dark shaft in the middle of the ring, but the data has floor there at -71.6. It is probably the lift; the passage stands on it. The ring has an inner edge at about 24 px from the middle, no drop: yours if you want it.',[832+dx,1136,896+dx,1270])
    a(f'beams-{s}',D,'Three narrow strips of bare paper run from the platform to the outer wall: raised beams with a pillar at the inner end, which I take to be out of reach. Not a gap in the drawing.',[788+dx,1186,940+dx,1322])
    a(f'shaft-{s}',['reviewer'],'The open shaft is a pit (W-12). '+('The drawn bottom is dark, about 12 yalm under the corridor.' if dx==0 else 'The 3D view of the whole zone shows another lift room below it. I found no rail between the two feet at the corridor and the shaft, so if people can drop in there and walk on below, it is a hole (W-11) instead: the data does not settle it.')+' The flat floor low in the shaft has no floor of its own here, as the surveyor suggested.',[804+dx,1172,924+dx,1293])
a('gates-width',['reviewer'],'The openings between the halls and at the two gates to the corridors are 24 px wide, the clear width between the pillars. The data gives door _112 a box of 46 px, which takes in the pillars. Door _11s stands on the west platform and needs no opening.')
a('closed-gates',D,'The gates at the north, side and outer ends of the halls have no door or exit in the data, so the wall goes on across them. The small pillars beside them are left out as nooks.',[704,724,1344,920])
a('raised-ways',D,'The two lines in each hall are the sides of a ramp that climbs south from -80 to -74; they start where the drop reaches about 1 yalm. Hall floor lies on both sides. No arrow needed: the ramp leads back up.',[814,910,1234,1016])
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Report, map 37/103, round r0

No remarks and no findings were open.

## Drawn
- Two halls of one shape, joined by an archway, each with a ramp in the middle and its two ledges.
- Two corridors, each with a lift room: bridge, round platform, open shaft as a pit, sloping wall feet.
- The east half is the west half moved by 320 px.

## Moved or left out on purpose
- Each corridor and the short neck north of its gate have one straight wall line; in the data they differ by about 4 px.
- Pillars beside the gates are left out as small nooks. The wall runs across gates with no door or exit in the data.
- Openings are 24 px wide, the clear width between the pillars, not the 46 px of the box of door _112.
- The four wall feet nobody reaches in each lift room are floor with pale walls.
- The flat floor low in each shaft is not drawn.

## Unsure
- East shaft: pit or hole. Another lift room lies below it, and I found no rail at the two feet by the corridor.
- The disc inside the ring is floor by the data only; no picture shows it.
- That nobody can get onto the three beams in each lift room is my reading of the 3D view; the data marks some of them as reached.
''')
