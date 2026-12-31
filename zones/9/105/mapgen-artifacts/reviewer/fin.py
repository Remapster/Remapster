import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="A small, clean map. Both new names, Stone Gate and Beaucedine Glacier, stand where the remarks ask, and walls, floor, stairs and exits are as they were. Whether the wall south of the east hall opens stays a question for the editors."
d['remarks']={"decorator:south-room-teleporter":"followed: the name stands in the door lettering right below the south room, 16 px from the platform, so it needs no leader; platform and steps are unchanged",
"decorator:stone-gate":"followed: the name stands in the door lettering beside the west corridor at the height of door _i97; the way stays open, with no bar, red arrow or wall line"}
json.dump(d,open(p,'w'),indent=1)
r=open('out/report.md').read()
a,b=r.split('## Routes',1)
a="""# Review r0 of 9/105 (Pso'Xja), regeneration ticket

No new finding. The two remarks are followed: Stone Gate names the door in the west corridor, Beaucedine Glacier the teleporter in the south room. Nothing else was lost or changed for the worse. The map has no game map, so it was compared with the texture and the heights only.

"""
b=b.replace("door _i97 is an opening. The lift now reads as floor (F001, fixed); walked again in r1.","door _i97 is an opening, now named Stone Gate beside it. The lift reads as floor (F001 stays fixed).")
b=b.replace("Open; the stairs from the north show the way up.","Open; the stairs from the north show the way up, and the name Beaucedine Glacier below the room says where the teleporter leads.")
b=b.replace("## Unsure\n","""- Beaucedine Glacier has no leader and stands outside the room's south wall. It is close, and nothing else is near that it could name (N-10).
- The Elevator leader crosses the hall's wall and the faint step rings. No free place for the name exists inside the hall.

## Unsure
""")
open('out/report.md','w').write(a+'## Routes'+b)
