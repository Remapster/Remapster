import json
H=[]
def h(id,who,text,box=None,meant=False):
    e={"id":id,"for":who,"text":text}
    if box: e["applies_to"]={"box":box}
    if meant: e["meant"]=True
    H.append(e)
D,V=["decorator"],["reviewer"];DV=D+V
h("terraces-left-out",DV,"The flat land at about 12 yalms round the halls and between the ruins is left as paper, as on the game map. The walkable data has pieces of it, but its walls rise 6 to 8 yalms from the floor and the ramps run through tunnels under it; no way up was found. Its edges are the paler lines.")
h("water-edges",D,"Every pool has a closed water edge in walls and a gap in the floor. Fill the water to that line; it needs no second edge. The fountain on the north plaza is a circle of 24 px round 1024,761; its ring and steps are yours.")
h("stairs-seen",D,"Stairs seen, drawn as plain floor: two flights in each hall down to the sunken floor (west: 385-450,705-762; 605-675,665-705; 200-245,935-1015; 205-235,1160-1240), the tunnels from the halls to the ruins, the two flights from the south plaza to the inner court at 905,1325 and 1143,1325, and the ramp at the north exit (1012-1036,600-645). The east side mirrors the west about x = 1024.")
h("rotunda",D,"The round junction between two halls has an open shaft over it, which the game map draws as two circles at 340,869 and 1708,869. A landmark there helps.")
h("causeway-gates",DV,"Doors _3e2 and _3e3 stand on the causeway between two pools. The game map draws the strip there as floor, so it is drawn as open causeway, with no room and no line across.",[978,870,1070,1355])
h("one-bar-per-hall",V,"The game map draws two bars across each hall. The data has one whole bar; of the other only its two stubs and rubble are left, so only the stubs are drawn.")
h("frame-cut",DV,"The outermost alcove of each outer hall reaches past the map's frame (to x = 29 and 2019). It is cut at the frame.",[60,1130,110,1262])
h("frame-cut-east",DV,"As frame-cut, on the east side.",[1938,1130,1988,1262])
for i,b in enumerate(([72,1060,128,1154],[1921,1060,1977,1154],[1504,557,1568,619],[480,558,544,619])):
    h("lower-chamber-%d"%(i+1),V,"A chamber level with the sunken floor; people enter it by a way under the walk round the hall, so it has no opening on the drawn level.",b,True)
for i,b in enumerate(([469,1226,505,1310],[1544,1226,1580,1310])):
    h("band-chamber-%d"%(i+1),V,"A chamber under the raised strip; its door opens under the strip's edge to the low basin beside it.",b,True)
json.dump(H,open('out/handoff.json','w'),indent=1)
open('out/replies.json','w').write('[]\n')
open('out/report.md','w').write("""# Report, 122/0 (Ro'Maeve), round r0, cartographer

There were no remarks and no findings.

## What is drawn

- The west half is drawn from the traced lines and mirrored about x = 1024 for the east. The outer halls are the north halls reflected across the round junction; three alcoves that differ have their own outlines. I laid the drawing over the texture maps on both sides.
- Halls, causeway, plazas: built walls and laid floor. The ruins between them: natural walls and ground.
- More than the game map shows: the alcoves of the halls, the lower chambers (dashed where a floor lies over them), the chambers by the middle ring, and the tunnels (dashed sides).

## Moved or left out on purpose

- The flat land at about 12 yalms is paper, as on the game map. The walkable data has parts of it, but I found no way up.
- The groups for rooms 518, 522 and 523 are gone. People walk through all three and the game map draws them as open ground, so they are floor with walls.
- One bar across each hall instead of the game map's two: the data has only stubs of the second.
- The outermost alcoves are cut at the map's frame.
- Where an alcove's wall and the hall's wall stand 5 to 8 px apart, one line stands for both.

## Unsure

- Whether the 12-yalm land is really out of reach. I measured the walls and ramps; I could not test it in the game.
- Built or natural: the stone is worn everywhere, and the split between the two is my choice.
- The dashed lower chambers make the outer side of each hall busy. If it reads badly, they are the first thing to thin out.
- The pale cliff lines follow the game map loosely; it draws more arcs than I kept.
""")
