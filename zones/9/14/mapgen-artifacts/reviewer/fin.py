import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="Rooms, doors, holes, stairs, hall and the one name are sound. The southeast corridor is closed at x 1280, but not at the fallen blocks: they fill it from wall to wall, and the map still shows a way past them and full lines behind."
d['remarks']={}
d['changes']=[]
d['new']=[{"role":"cartographer","cell":"I-9/d3","box":[1180,1136,1284,1168],"ids":["wall-tb9737","wall-2","floor-8"],"severity":"medium","category":"wrong",
"title":"The southeast corridor is open at the fallen blocks that fill it",
"text":"The blocks at x 1180 to 1228 lie on open floor with no wall line, and the corridor behind them has lines of full strength to x 1280. A player reads a way past them. E-01 (walls page, Akaden and Spalose, 2026-12-30) makes a heap of rocks that fills a way from side to side a wall line, also where the game map draws the way through. In 3D this heap does fill it: on the north side a leaning slab meets the wall from about x 1202 to 1214, on the south side blocks and a fallen column stand against the wall from about x 1186 to 1210. The space under the slab at the north wall is only about knee-high at its west end, so it is no way. Over the top there is only a slab tilted by about 40 degrees, with a drop of about 2 yalm behind it; nothing shows that people can use it. Right: one built wall line across the corridor at the heap, joined to both side walls, for instance along its west foot from about (1201, 1139) to about (1187, 1165). Its exact course is yours, with a bend where a drawn block is in the way; the blocks keep their shapes. Split wall-tb9737 and wall-2 where the new line meets them, and give the parts east of it, with the end wall at x 1280, data-unreached=\"1\" (F-03), so that they turn pale. The floor stays as it is. This keeps what southeast-corridor-closed asks: the end wall at x 1280, the corridor and the blocks all stay. Your handoff rubble then needs new words. Also in: J-9."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of the regeneration (ticket #1753), map 9/14

- The ticket's point is not met yet. No role ran before this review, and the map still has open floor at the fallen blocks and lines of full strength behind them. Raised for the cartographer, medium: a wall line at the blocks (E-01), pale lines from there to x 1280 (F-03).
- The 3D view shows no way past the heap on the floor. It stands against both side walls. At the north wall there is a low space under a leaning slab, about knee-high at its west end.
- The remark southeast-corridor-closed is kept by this: the end wall at x 1280, the corridor and the blocks stay. The heap rule of E-01 is the editors' own.
- Everything else is clean. No finding was open.
- What the tools list and why it is fine: `lint`'s two loose ends are the sides of the platform's steps; the three drops are the fallen blocks, part of the finding; the way to 9/13 at (902, 928) lies 16 yalm higher, and the hall's wall is solid there.

## Routes

- Teleport platform to the south terrace: F-9, G-9, H-9, H-8. Clear; the steps show the way off the platform.
- South terrace to 9/15 by both landings: H-8, G-8 and H-8, I-8. The stairs fade out between whole walls; it reads as a way on.
- South terrace to the southeast corridor's end: H-8, H-9, I-9, J-9. The blocks look passable and the rest looks reached: raised.
- North terrace to the northern rooms on both sides: H-7, H-6, G-6, G-7 and H-7, H-6, I-6, I-7. All doors open; the terrace has no way down into the hall, and its parapet shows that.
- Northwest rooms: F-7, F-6, G-6. Northeast rooms: I-6, J-6, J-7. Each group has no way to the others on this map: people arrive from 9/13 and leave through the holes to 9/15.

## Unsure of

- **Climbing over the blocks (I-9/d2).** By the height map alone, people could step up from the west onto the tilted slab (about 40 degrees, under the 50 that count as walkable) and jump down about 2 yalm on the east side; the way back needs a step of more than 1 yalm. The floor data also runs on across the heap. I do not count this as a way: pictures and heights do not tell what stops people in the game. One try in the game would settle it. If people get over, the wall line has to go again.
- **Maps 9/101 to 9/104.** The ticket says they close the same kind of corridor at the rockfall. Their drawings are not in this folder, so I did not compare them (Z-01).
- **The solid wall at x 1280.** The remark names it from the collision data; I saw only that the floor data stops there.
- **The hall's open middle.** It is bare paper, where the game map fills the whole square. An earlier finding (F003) settled this.
""")
