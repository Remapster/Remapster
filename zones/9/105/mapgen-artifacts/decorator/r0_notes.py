import json
h=[e for e in json.load(open('out/handoff.json')) if e['id']!='west-door-jambs']
for e in h:
    if e['id']=='elevator':
        e['text']=e['text'].replace("Nobody confirmed it in the game.","The brief's table of exits now has a way to 9/16 at (1025, 1027), set by hand, which fits. Nobody confirmed it in the game.")
h+=[
{"id":"teleporter-name","for":["reviewer"],"text":"Beaucedine Glacier names the platform in the south room (remark south-room-teleporter). It stands below the room, 16 px from the platform, so it has no leader (N-10; the remark asks for one only when the name is not close). It is a teleporter, so no exit arrow.","applies_to":{"box":[934,1096,1130,1216]}},
{"id":"stone-gate-name","for":["cartographer","reviewer"],"text":"Stone Gate names the door _i97 at (896, 1008) (remark stone-gate). The corridor stays open and nothing is drawn at the door, as the remark asks. 3D shows a frame about 2 px deep on each side of the door; with this remark it needs no jambs in the floorplan. This replaces the earlier entry west-door-jambs.","applies_to":{"box":[764,992,912,1024]}}]
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Decorator, map 9/105

There is no game map and no open finding for this map. All shapes come from the texture map, the height map and the 3D views.

## The remarks of this run
- south-room-teleporter, done: Beaucedine Glacier, type door, stands just below the south room. It is 16 px from the platform, so it has no leader. The platform and its steps are as they were.
- stone-gate, done: Stone Gate, type door, stands west of the corridor at the height of the door (896, 1008), without a leader. The way stays open: no bar, no arrow, no wall line. In 3D the door fills the way there.

Nothing else on the map changed: decor.svg and the three older labels are the same.

## Drawn before
- Stairs: two flights in the north corridor, one each at the north end of the west and east corridors, the flight up to the platform in the south room, and the first treads beyond both exits.
- Rift hall: the lift plate in the middle, its four pillars, and the low steps round it as three pale rings.
- Labels: The Shrouded Maw at both exits, and Elevator.

No water, trees, one-way arrows or portals: the data shows none.

## Unsure
- Elevator: the data suggests that the lift comes down to this floor, and the table of exits now has a way to 9/16 there, set by hand; nobody confirmed it in the game.
- The leader of Elevator crosses the pale rings and the hall's wall, more than the one line N-11 allows. There is no room for the name inside the hall.
- Beaucedine Glacier stands 7 px above the name of the west exit. They differ clearly in size and strength; higher up it would touch the room.
- With no mark at the door, only the height of the name Stone Gate shows where in the corridor the door is. A short leader would show it, if the editors want that.
''')
