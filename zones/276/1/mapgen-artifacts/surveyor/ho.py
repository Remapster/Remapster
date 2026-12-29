import json
p='out/handoff.json'; h=json.load(open(p))
o=[]
for e in h:
    i=e['id']
    if i=='missing-east-way':
        e={"applies_to":{"box":[335,196,415,248]},"for":["cartographer","reviewer"],"id":"east-hall",
        "text":"The platform at (341, 222) and the corridor east of it, height 460.5, are in the data now and show. The square hall has walls but no floor: its roof is cut off and the foot of its walls shows as a ring. The outer face of the ring is x 365 to 413, y 198 to 246, the same square as on the game map; the inner face is about 2 map units farther in. The wall preview gives this hall no usable lines, only a few short strokes at the north wall (384 to 394, 198), because lines are traced from floor: draw the square by hand and leave those strokes out. The teeth on the ring are cut wall relief, not shape. The hall is open to the corridor on its west side at y 219.5 to 224.5; the thin bar left at x 367.3 is the door frame, so draw no line across there. The door leaves are removed, and the ledges on them (P74 in the brief, at 463 to 472) are no floor."}
    elif i=='broken-bridges':
        e['text']="Pieces of broken bridges hang in the air. The game map draws those at (309, 236), (258, 271), (293, 345) and (298, 352), and all four show. The one at (298, 352) is in the data since this run, as a shape with no walkable floor: its place and outline are in the picture and in the wall preview. Two more are in the data and not on the game map: (281, 266) and (309, 358)."
    elif i=='four-doors':
        e['text']=e['text'].replace("the thin bars across the corridors in walkable.geojson and in the brief (P68, P69, P72, P73) are those ledges","the thin bars across the corridors in walkable.geojson and in the brief's table of upper pieces are those ledges")
    o.append(e)
json.dump(o,open(p,'w'),indent=2,ensure_ascii=False)
