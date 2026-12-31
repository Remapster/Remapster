import json
p='out/review-delta.json'
d=json.load(open(p))
d['summary']="The map is clean and every hall, doorway and corridor can be followed. The red arrow at the north ledge is gone with the ledge whole, and the three platforms are the asked stencil at the asked places. No findings; whether the low court should have paler lines is a question for the editors, in the report."
d['remarks']={"decorator:no-drop-north-ledge":"followed","decorator:platform-stencil":"followed"}
c=d['coverage']
c['F-8']="west side of the upper bend, one clean corner, joined to the west chamber"
c['F-9']="west half of the west chamber; its north and south doorways are open and the walls join"
c['G-9']="middle corridor, south chamber and lower bend; each doorway is an open gap in one wall line"
c['H-9']="door _20o is open, the six stair lines run nearly wall to wall, the corridor ends in a wall; the new small name Arrapago Remnants stands clear beside it, as N-02 asks"
c['H-7']+="; the low court is out of reach by the data and floor on the game map, so by F-03 its line strength is the editors' to decide (report)"
c['H-8']+="; _20u, which doors lists, is a lid in the floor at the south door and needs no opening"
json.dump(d,open(p,'w'),indent=1)
