import json
p='out/handoff.json'; H=[e for e in json.load(open(p)) if not e['id'].startswith('grille-')]
for n,x,y in [("northwest",752,912),("north",1104,912),("middle",1008,1072),("southwest",880,1200),("east",1232,1040),("south",1072,1296)]:
    H.append({"id":"tower-"+n,"for":["decorator","reviewer"],"applies_to":{"box":[x-18,y-18,x+18,y+18]},
     "text":f"tower-rings-out: a tower stands here, its middle at about ({x}, {y}). Its plan, stairs and closing wall are left out on purpose; the natural ground runs on with no hole and no line. The stencil tower-beaucedine goes here. No steps and no exit label: the stairs are shut (E-11)."})
json.dump(H,open(p,'w'),indent=1)
