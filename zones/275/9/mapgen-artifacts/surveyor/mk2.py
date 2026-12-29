import json
C=["cartographer","reviewer"]
def h(id,box,text,f=C): 
    d={"id":id,"for":f,"text":text}
    if box: d["applies_to"]={"box":box}
    return d
L=[
h("one-storey",None,"One trim, halls, shows the whole map. All floor people walk on is one storey. Every level 1 piece in brief.md (P1, P40, P43, P47, P48 and the small ones) is carving, a wall top or collision data high on the walls, so none is a bridge: draw no floor-L1 and no walls-hidden for them."),
h("ledge-186",[265.5,210,294,238.5],"P1 is a ring at height 186, 26 yalm over the floor of the square hall. The cover lists it as floor no picture shows. Nothing is drawn there in the game's 3D shapes, so it is marked as not floor. Leave it out."),
h("wall-brackets-long-hall",[218,275,246,283],"P40 and P43 are two big brackets on the side walls of the long hall, 174 to 178 high, over side strips at 168. They are cut away. The small diamonds left at (222, 279) and (242, 279) are their lower tips: the wall runs straight past them."),
h("plinths-behind-walls",None,"A low stone plinth, about 1 yalm high, runs along the walls of both halls. Its pieces are longer than the walls and stick out behind them as thin arms: at the square hall two to the north (u 268 and 292, v 203 to 211), one to the east (u 293 to 301, v 236) and a stub at (268, 238); at the long hall at (250, 260) and (218, 260), and at u 220 and 244, v 283 to 288 and v 306 to 309. The data counts them as floor, but they lie behind the wall and the game map does not draw them. Cut their wall lines and close the hall's wall across them."),
h("sealed-corners",[218.5,265,245.5,272.5],"In the two southern corners of the long hall's low end, a slanting wall 6 yalm high cuts off a triangle of floor (u 219 to 225 and 239 to 245, v 266 to 272). Its floor shows in the picture, but nobody seems able to get in. The game map draws the hall as a plain rectangle there. The slanting wall is what people stand in front of."),
h("ramp-long-hall",[222,271,242,289],"The long hall climbs from 160 in the north to 170 in the south by a ramp in the middle (u 226 to 238, v 272 to 283). On both sides lies a strip at 168, open to the top of the ramp in the south. Its edge to the ramp is a drop, about 7 yalm in the north and nothing at v 283. The game map does not draw this drop."),
h("closed-ends",None,"The wall preview closes some corridor ends that are passages or doors to other maps of the zone in brief.md: about (266, 184), (227, 200), (208, 219), (297, 248) and (256, 305), with short bits at (192, 258) and (208, 322). They stay open."),
h("chamber-brackets",[200,192,264,256],"In the three round chambers the brackets and door heads beside the doors are cut away. The chambers are plain octagons. Short lines just inside their corners by the doors come from small slivers of carving left there, not from walls."),
h("removed-shapes",None,"The trim removes nothing the game map draws: only ceilings, beams, door heads, brackets and wall tops go.",["reviewer"]),
]
json.dump(L,open('out/handoff.json','w'),indent=1)
