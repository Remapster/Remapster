import json
t=json.load(open('out/trim.json'))
w="cornices, beams and column caps along the walls, 5 yalm over the hall's floor (4 to 5): nobody can reach them"
ops=[([194.8,246,231.5,269.8],[8.5,14],w+"; north-west stable"),
([194.8,274.4,231.5,297.5],[8.5,14],w+"; south-west stable"),
([282.8,246,317.6,269.8],[8.5,14],w+"; north-east stable"),
([282.8,274.4,317.6,297.5],[8.5,14],w+"; south-east stable"),
([242.5,211,266,246],[8.5,14],w+"; north stable"),
([243,259,269.2,286.2],[2.5,12],"stove top, door lintels and cornices of the hub, whose floor is at 0"),
([243,298,269.2,313],[2.5,12],"door lintels, cornices and column caps of the desk hall, whose floor is at 0"),
([198,307,232,326],[-2.45,6],"stall, column caps, lintels and shelves of the west race hall, whose floor is at -4"),
([282.8,307,316.5,326],[-2.45,6],"stall, column caps, lintels and shelves of the east race hall, whose floor is at -4")]
for b,h,y in ops: t['trims'][0]['ops'].append({"op":"notfloor","box":b,"h":h,"why":y})
json.dump(t,open('out/trim.json','w'),indent=1)
