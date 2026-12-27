import json
p='out/handoff.json'; h=json.load(open(p)); d={x['id']:x for x in h}
C,D,R='cartographer','decorator','reviewer'
def put(i,f,b,t): d[i]={'id':i,'for':f,'text':t,'applies_to':{'box':b}}
put('east-stairs',[C,D,R],[300,245,321,251],"One flight of stairs fills the east corridor from u 305 to 318, wall to wall, and climbs east from -0.2 to 7.8 yalm; flat floor before and after it. The two dark bands in the picture are only another stone on the same steps, not two flights. The wall lines miss most of the sides from u 306 on; the walls run straight on to the open end at u 320.")
put('trap-door',[C,D,R],[294,259,299,264],"The door at (296, 260.5) is a real double door, 5 yalm wide (u 295 to 297), narrower than the corridor behind it. The white holes left and right of it are its frame cut by the trim, not openings. The brief has a trap door in the floor just south of it, at (296, 261.5). In the data the floor there is closed and level at -0.2, so the trim shows plain floor and no pit. This map has no floor below it.")
put('passage-ends',[C,R],[223,212,321,332],"The straight floor edges at (224, 216), (320, 248) and (288, 328) are where this map's data is cut at the passages to 151/6, 151/2 and 151/5. They are no walls. The trim ends there too; what lies past them is not in the pictures.")
put('ground-kinds',[C,R],[166,212,320,332],"What the pictures show of the ground: the great hall (box 227, 243, 269, 285) has earth with grass and moss, an uneven rock wall, and no ceiling in this map's data. The corridors and the three small rooms have bare brown ground of one texture with no paving to see, but straight walls of set stones. The choice of floor class is yours.")
d['rock-pillars']['text']=d['rock-pillars']['text'].replace("The small grey","All of them are solid: no floor inside, no holes or pits. The small grey")
json.dump(list(d.values()),open(p,'w'),indent=1)
