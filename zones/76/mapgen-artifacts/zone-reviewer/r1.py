import json,re
why={
"F001":"All five platforms are the square with the disc, in the same size and line as on 76/4.",
"F002":"All six platforms are the square with the disc, without fill, as on 76/4.",
"F003":"All five platforms are there, at the places named, drawn as on the other maps.",
"F004":"Square and disc are thin brown lines without fill, as on 76/4.",
"F005":"The plinths are gone; the hall is plain floor like those of 76/2 and 76/3.",
"F006":"The lines of all twelve flights cover only the steps, as on the other maps.",
"F007":"Both flights cover only the steps and no longer touch the walls.",
"F008":"The cross stands at (1024,1088), in the same size as the three on 76/1, and the way round it is open.",
"F009":"Every doorway is a short neck now, as on the other maps. The necks are 2 px wider than there, which is a finding of its own, low.",
"F010":"Every doorway is a neck 6 px long and 8 px wide, as on 76/2, 76/3 and 76/5."}
ids=["wall-112","wall-113","wall-101","wall-103","wall-19","wall-20","wall-245","wall-247"]
s=open('maps/1/drawing.svg').read(); assert all(f'id="{i}"' in s for i in ids)
new=[dict(map="76/1",role="cartographer",cell="H-6",box=[1019,797,1029,803],ids=ids,severity="low",category="correctness",title="The necks of the doorways are 10 px wide, on the other four maps 8",
text="The two sides of each doorway stand 10 px apart here, at (1024,800) on x 1019 and 1029. On 76/2, 76/3, 76/4 and 76/5 they stand 8 px apart, on 1020 and 1028. The doors are the same on all maps, 5 yalms in doors.md, which is 8 px. Right: the sides 4 px to each side of the doorway's middle, with the ends of the walls and the floor that meet them. It holds for every doorway of this map, also those between two rooms side by side (wall-19 and wall-20); the ids are examples.")]
json.dump({"format":"remapster-review-delta/1","summary":"The five maps now read as one hand: platforms, doorways, plinths, stairs and the cross-shaped walls are drawn alike. All ten findings are fixed. One blemish is left: the doorways of 76/1 are 2 px wider than those of the other maps.","new":new,"changes":[dict(id=k,status="fixed",why=v) for k,v in why.items()]},open('out/review-delta.json','w'),indent=1)
