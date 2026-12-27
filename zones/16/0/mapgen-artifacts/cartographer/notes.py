import json
dr=["decorator","reviewer"]; h=[]
for i,n,b in [("west","West",[388,576,928,926]),("north-east","North-East",[1184,420,1662,796]),("middle","Middle",[964,676,1312,964]),("south-west","South-West",[644,960,1184,1408])]:
    h.append(dict(id="island-"+i,**{"for":dr},meant=True,text=f"The {n} Island has no way on foot to the exit: memory streams carry players between the islands. The gap round it is right.",applies_to={"box":b}))
h+=[
dict(id="gaps-plain",**{"for":["reviewer"]},text="The seven closed gaps inside the islands are drops into the same empty space as outside, with no walked floor below. By the letter of W-12 they could be pits. They have no data-pit mark on purpose: tried in a preview, the brown fill was the strongest thing on the map, made the big gap of the South-East Island look like ground of its own, and set the gaps apart from the same emptiness outside. The game map shows both alike. To change it: data-pit=\"1\" on wall-t1a862, wall-t9bc0a, wall-t69677, wall-t71e46, wall-t39acd, wall-t186fa, wall-ta2fe3."),
dict(id="ruins",**{"for":dr},text="The short straight lines are free-standing ruined brick walls, up to 25 yalms long. Only the longer ones are drawn; pillars and stumps are left out. Their loose ends are meant. The game map does not show them.",applies_to={"box":[700,790,890,900]}),
dict(id="ruins-south-east",**{"for":dr},text="Ruined walls as in the West Island, in three groups: near 1240,1200, near 1480,1250 and near 1597,1360. Loose ends are meant.",applies_to={"box":[1210,1160,1625,1400]}),
dict(id="gates",**{"for":dr},text="Three gates (_0gd, _0g0, _0gc) and the exit z0g0 each have a short wall on both sides of the opening, as wide as the door. Behind each of the three is a small round end with a structure in its middle, not drawn: near 416,768, 1056,1280 and 1376,1280."),
dict(id="spire",**{"for":dr},text="The Spire of Holla on its platform is not drawn here: it is a landmark, about 1308,776 to 1572,1096. The floor past the exit runs up to its foot at y 994.",applies_to={"box":[1308,776,1572,1096]}),
dict(id="stream-doors",**{"for":["reviewer"]},text="The doors with their foot at 99 yalms (_0g1 to _0gb) stand on open floor at the memory receptacles. No wall is there, so no opening is needed.")]
json.dump(h,open("out/handoff.json","w"),indent=1)
