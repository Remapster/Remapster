import json
W="small holes 5 yalm and more up the cave wall, which nobody can reach: "
B=[([140,165,265,221],[5,20],"north and northwest caves"),([140,221,232,264],[5,20],"northwest and middle caves"),
([247,221,265,231],[5,20],"south end of the north cave"),([232,243,250,264],[5,20],"east side of the middle cave"),
([202,264,250,275],[5,20],"south side of the middle cave"),([250,243,292,275],[5,20],"east middle cave"),
([280,238,292,243],[5,20],"northeast corner of the east middle cave"),
([286,185,345,217],[5,20],"northeast cave"),([291,217,345,228],[5,20],"south ends of the northeast cave"),
([322,229,385,280],[-5.5,12],"low east cave, floor -10"),([346,215,385,229],[-5.5,12],"north end of the low east cave, floor -10"),([316,254,322,264],[-5.5,12],"west end of the low east cave"),
([140,265,179,310],[14.5,32],"southwest cave, floor 9 to 10")]
d=json.load(open('scratch/trim-single.json'))
d['trims'][0]['ops']+=[{"op":"notfloor","box":b,"h":h,"why":W+w} for b,h,w in B]
json.dump(d,open('out/trim.json','w'),indent=1)
