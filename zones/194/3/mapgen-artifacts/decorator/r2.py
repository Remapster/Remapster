import json
p="out/labels.json";d=json.load(open(p))
d["labels"]=[l for l in d["labels"] if l["id"]!="place.marguerite-tower"]+[{"id":"place.marguerite-tower","type":"place","anchor":{"map":[1056,1250]},
"label":{"text":"Marguerite Tower","align":"center","valign":"middle","offset":[0,0]},
"note":"gamemap: printed at (1026, 374), under the title; stands by the drawing instead, as F002 asks and as on 194/14"}]
json.dump(d,open(p,"w"),indent=2)
p="out/handoff.json";h=[e for e in json.load(open(p)) if e["id"]!="tower-name-in-title"]
for e in h:
    if e["id"]=="beyond-game-map":
        e["text"]="The game map does not draw the platforms' small flights of steps (two treads each) or the dome in the round room (two circles). They are real, and drawn small on purpose. The devices and orbs on the platforms are left out, as on 194/1 and 194/2 (F003). The six round stones at the dome's foot and the four holes are too small to draw."
json.dump(h,open(p,"w"),indent=1)
json.dump([
{"id":"F002","reply":"fixed","text":"Marguerite Tower is a place label under the south chamber, centred at (1056, 1250), between the grid lines at 1216 and 1344.","changed":["place.marguerite-tower"]},
{"id":"F003","reply":"fixed","text":"The six circles are taken out. The platforms and their steps stay.","changed":["device-nw","device-ne","device-sw","device-se","device-north","device-south"]}],open("out/replies.json","w"),indent=1)
open("out/report.md","w").write("""# Decorator, map 194/3, round r2

## Findings

- F002, fixed: Marguerite Tower is a place label under the south chamber.
- F003, fixed: the circles on the six platforms are gone; their steps stay.

## Drawn

- Entrance stairs: five flights with their landings, from the height map. Fewer treads than there are steps (F-08).
- Platforms of the magic devices: two treads each for the flight up the front.
- Round room: the stone dome, as two circles. The game map does not show it.
- No water: none shows on this map.

## Labels

- East Sarutabaruta stands where the game map prints it, its arrow pointing north from the end of the stairs.
- Marguerite Tower: the game map prints it under the title; here it stands by the drawing.

## Unsure

- The way to the room at I-8 and the round room is hidden under the stairs, through a false wall. R-07 allows a label only where the game map or a remark names the door, so I set none. An editor may want one.
""")
