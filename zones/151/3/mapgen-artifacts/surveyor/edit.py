import json
p='out/handoff.json'; h=json.load(open(p))
h=[x for x in h if x['id']!='open-ends']
for x in h:
    if x['id']=='pool':
        x['text']="The round basin in the middle of the hall is a pool with a stone rim, water at 40.2 yalm: water, not a hole or pit. It looks nearly black in the picture; the game's map draws it green. The wall lines do not trace the rim. The survey found no hole or pit on this map."
h+=[
{"id":"open-ends","for":["cartographer","decorator","reviewer"],
 "text":"The two open ends are passages to other maps of the zone, not zone exits: west at (208, 280) to map 151/2, at 31.8 yalm, and south at (256, 344) to map 151/4, at 55.8 yalm. The floor data of this map stops there with a straight cut, which is no wall. Leave both open. The game's map draws the way on, fading out, to about x 204 in the west and x 252 in the south."},
{"id":"stairs","for":["cartographer","decorator","reviewer"],"applies_to":{"box":[208,278,272,346]},
 "text":"Four flights in the two narrow passages, 3.2 map units wide, in steps of about 0.25 yalm; the ends are read from heights, to about half a map unit. West: x 208 to 222 at y 278.4 to 281.6, up to the east, 31.8 to 39.8 yalm, and it runs on past the open end or stops at it. South, on the way from the hall: x 272 to 265.5 at y 326.4 to 329.6, up to the west, 39.8 to 44; y 329.6 to 342.6 at x 262.4 to 265.6, up to the south, 44 to 52; x 262.2 to 256 at y 342.4 to 345.6, up to the west, 52 to 55.8. The two corners between them are flat landings. The steps hardly show in the picture; the two dark cobbled bands in the west flight, x 212 to 215 and 218.5 to 221.5, are only its texture. The hall and the wide passages are flat at 39.8."},
{"id":"passage-lamps","for":["cartographer","reviewer"],"applies_to":{"box":[228,260,284,330]},
 "text":"The five dark octagons in the wide passages, at (232.6, 264.5), (244.5, 264), (232.1, 276.2), (279.6, 313) and (279.9, 324), are fire stands about 3 yalm high (tr_fire2), single objects on the floor. They are no holes and no walls, and the floor runs on under them. The game's map draws none of them."}]
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
