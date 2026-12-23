import json
fx={"F001":"the parapet ends at y 980; the gallery is open from y 966 to 980 where 9/6's stairs arrive, and a piece of the stairs lies west of it",
"F002":"only the balcony on the south wall has floor, with a line along its north edge; the shaft is open, as on 9/5",
"F003":"the label is gone, and no name on the map points to a way out it does not have",
"F004":"Lift stands south-east of the hall in the zone's style, with a leader that ends in the lift; it crosses a few lines but reads clearly",
"F005":"the platform is drawn as on 9/7, and Lift stands just above the hall",
"F006":"both platforms are drawn and both lifts are named; their line is heavier than on the other maps, which is a new low finding",
"F007":"the four lifts are 9/4's two squares and each is named; the pits are single squares and no longer look like lifts",
"F008":"the lift in the hall is named like the other four, with a leader that ends on it",
"F009":"a red arrow points into each of the two holes, as on 9/5 and 9/12",
"F010":"Lift is in light italics like the others and the triangle is gone",
"F011":"Lift is in light italics like the others",
"F012":"the drop is a red arrow that ends at the hole, as on 9/5, 9/12 and 9/14",
"F014":"only the two terraces and the stairs have floor, the middle is open, and the stairs run on a little to the north, towards 9/15"}
op={"F013":"9/13 has not changed: the triangles still point away from the holes, and it is now the only map that marks a drop so",
"F015":"9/15 has not changed: the west passage still stops dead at y 960",
"F016":"9/8 has not changed: its doors are still as wide as the passages",
"F017":"9/9 has not changed: its doors are still as wide as the passages",
"F018":"9/10 has not changed: its doors are still as wide as the passages",
"F019":"no answer from the owner yet, and none of the four maps has changed"}
ch=[dict(id=k,status=s,why=v) for d,s in((fx,"fixed"),(op,"open")) for k,v in d.items()]
new=[dict(map="9/6",agent="decorator",cell="H-8",box=[990,995,1058,1040],ids=["lift.shaft"],severity="low",category="design",title="Lift is lettered in another style than on the other maps",
 text="The new label lift.shaft is larger and dark (type place). Every other round lift in the zone is named in small light italics, type door (type region on 9/7, which looks nearly the same). The shaft only passes this level, behind the balcony's parapet, so the name should not be the loudest on the map. Use type door at the same place."),
 dict(map="9/12",agent="decorator",cell="H-7",box=[950,886,1098,906],ids=["lift-west","lift-east"],severity="low",category="design",title="The lift platforms are drawn in wall ink",
 text="lift-west and lift-east have the class rm-s-building, a thick dark line that runs into the two rings round it and reads as a third wall. 9/13 below draws the same two platforms, and 9/1, 9/2, 9/4, 9/5, 9/7 and 9/16 theirs, in thin brown (rm-s-decoration or rm-s-detail). Use rm-s-decoration, with the same radius of 9.")]
json.dump({"format":"remapster-review-delta/1","summary":"The nine changed maps now fit their neighbours: the stairs between 9/5 and 9/6 are open on both, the shafts and the great hall are open where there is no floor, and every lift and drop is marked. Thirteen findings are fixed. Only blemishes are left for the roles, two of them new, and the question to the owner about the wings that 9/8 to 9/11 share.","new":new,"changes":ch},open("out/review-delta.json","w"),indent=1)
print(len(ch))
