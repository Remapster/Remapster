import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The southeast corridor now ends at a wall line at x 1280, joined to both side walls, with nothing drawn past it, as southeast-corridor-closed asks. The hall's west and east walls are whole again. Rooms, doors, holes, stairs and the one name are sound, and no fault is left."
d['remarks']={"cartographer:southeast-corridor-closed":"followed"}
d['new']=[]
d['changes']=[{"id":"F004","status":"fixed","why":"both hall walls (x 902 and x 1146) now run at full strength past the stairs; only the floor, the stairs and the inner sides at x 928 and x 1120 fade"}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of the regeneration (ticket #1082), map 9/14

- The ticket's point is met: the southeast corridor is closed by a wall line at x 1280, from side wall to side wall, and the short way past it is gone. The corridor and the fallen blocks stay (southeast-corridor-closed).
- F004 is fixed: the hall's west and east walls run whole past the stairs down to 9/15.
- No new findings. The name Beaucedine Glacier at the teleport platform is small, pale and clear of the walls (N-02).
- What the tools list and why it is fine: `lint`'s two loose ends are the sides of the platform's steps; the three drops are the fallen blocks; the way to 9/13 at (902, 928) lies 16 yalm higher, and the hall's wall is solid there.

## Routes

- Teleport platform to the south terrace: F-9, G-9, H-9, H-8. Clear; the steps show the way off the platform.
- South terrace to 9/15 by both landings: H-8, G-8 and H-8, I-8. The stairs fade out between whole walls; it reads as a way on.
- South terrace to the southeast corridor's end: H-8, H-9, I-9, J-9. It reads as a dead end now. The blocks look passable (see below).
- North terrace to the northern rooms on both sides: H-7, H-6, G-6, G-7 and H-7, H-6, I-6, I-7. All doors open; the terrace has no way down into the hall, and its parapet shows that.
- Northwest rooms: F-7, F-6, G-6. Northeast rooms: I-6, J-6, J-7. Each group has no way to the others on this map: people arrive from 9/13 and leave through the holes to 9/15.

## Unsure of

- **The fallen blocks in the southeast corridor (I-9/d3, J-9/a3).** They take most of the width, and nobody has tested in the game whether people get past. If they cannot, E-01 (walls page) puts the wall line at the blocks. The remark keeps them as they are, so I raised nothing. A question for the editors.
- **The corridor's end against the game map.** The game map lets the corridor run on to about x 1296 and fade out. The remark goes before it. I saw that the floor data stops at x 1280; I did not check the solid wall in the collision data that the remark names.
- **The hall's open middle.** It is bare paper, where the game map fills the whole square. An earlier finding (F003) settled this; the editors may still want it marked as lower.
""")
