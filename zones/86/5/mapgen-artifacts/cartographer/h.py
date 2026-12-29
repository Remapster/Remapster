import json
def e(i,w,t,b,**k): return dict(id=i,**{'for':w},text=t,applies_to={'box':b},**k)
D,R='decorator','reviewer'
json.dump([
e('west-pool-rim',[D,R],"The wall runs round the whole west pool, also the part under the low rock roof. The space between that wall and the floor's edge is water, left without floor on purpose: fill it as a pool. The three hexagons in the texture are rock pillars; they are not drawn. The game map leaves the wall open here and shows a loose green patch.",[896,1024,960,1088],meant=True),
e('east-pool-rim',[D,R],"As at the west pool: the wall runs round the small east pool, and the space without floor inside it is water for the decorator to fill. The game map leaves the wall open and shows its green patch further north-east.",[1096,988,1124,1018],meant=True),
e('nw-stream-gap',[D,R],"The gap in the floor is a strip of shallow water, under 1 yalm deep, that people wade through to the passage to 86/4. The decorator fills it. No wall crosses it. The floor kept along the north wall is only about 4 px wide. The game map draws plain floor here.",[868,862,884,882],meant=True),
e('passages-open',[D,R],"The brief lists three passages, two to 86/4 and one to 86/11, so the walls are open there and the floor runs on past the cut. The game map closes all three ends, and in the 3D picture a rock face stands across each, which I take to be the door.",[854,882,1002,1250]),
e('ramp-steps',[D,R],"Seven ramps between the chambers have low, broken rock steps across them, near (988,866), (1048,1052), (990,1058), (1120,1062), (1120,1112), (990,1130) and (1050,1178). The rises over 1 yalm are only at the sides, and people walk past them. The game map draws none, so they have no line.",[960,850,1138,1200]),
e('wall-holes-left-out',[R],"The narrow spikes in the data are holes high in the rock and the two standing rocks are small: the wall runs straight past all of them. Traced lines that follow them are left out or shortened, and the traced lines of one side of the cave are joined into one.",[860,840,1128,1192]),
],open('out/handoff.json','w'),indent=1)
